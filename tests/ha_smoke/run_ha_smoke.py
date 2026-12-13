#!/usr/bin/env python3
"""Rooktest in een echte Home Assistant: package + voorbeeldintegratie tegen de mock-server.

Wat het doet:

1. start de mock-server;
2. maakt een tijdelijke, minimale HA-configuratie (geen discovery, geen recorder) met het
   package uit examples/home-assistant/packages en de voorbeeldintegratie;
3. start Home Assistant (``hass``), doorloopt de onboarding via de API;
4. controleert dat de REST- en template-sensoren echte waarden hebben;
5. stelt de voorbeeldintegratie in via de config flow (zoals een gebruiker in de UI doet);
6. stuurt een ondertekend webhook-event van de mock naar HA en controleert de automatisering.

Vereist een omgeving met ``homeassistant`` geïnstalleerd (zie de workflow ``ha-smoke``)::

    python tests/ha_smoke/run_ha_smoke.py            # test en stop
    python tests/ha_smoke/run_ha_smoke.py --keep     # laat HA draaien (voor screenshots)
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import aiohttp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "examples" / "mock-server"))
import mock_server  # noqa: E402

HA_PORT = int(os.environ.get("HA_SMOKE_PORT", "18123"))
MOCK_PORT = int(os.environ.get("MOCK_SMOKE_PORT", "18080"))
HA = f"http://127.0.0.1:{HA_PORT}"
CLIENT_ID = f"{HA}/"

CONFIGURATION = """
# Minimale configuratie voor de rooktest (geen default_config: geen discovery of recorder)
homeassistant:
  name: Voorbeeldhuis
  latitude: 52.09
  longitude: 5.12
  elevation: 5
  time_zone: Europe/Amsterdam
  unit_system: metric
  currency: EUR
  country: NL
  language: nl
  packages: !include_dir_named packages
http:
  server_host: {host}
  server_port: {port}
api:
config:
frontend:
onboarding:
webhook:
logger:
  default: warning
  logs:
    custom_components.open_koppelingen_voorbeeld: debug
"""

EXPECTED_STATES = {
    "sensor.voorbeeld_prijzen_vandaag": None,
    "sensor.voorbeeld_leveringstarief_stroom": "0.26",
    "sensor.voorbeeld_stroomverbruik_gisteren": None,
    "sensor.voorbeeld_teruglevering_gisteren": None,
    "sensor.voorbeeld_volgende_afvalophaling": None,
    "sensor.voorbeeld_stroomprijs_nu": None,
    "sensor.voorbeeld_goedkoopste_kwartier": None,
    "sensor.voorbeeld_afval_morgen": None,
    "sensor.voorbeeld_volgende_afvalsoort": None,
}
BAD = {"unknown", "unavailable", "", None}


def log(msg: str) -> None:
    print(f"[ha-smoke] {msg}", flush=True)


def build_config(config_dir: Path, host: str) -> None:
    (config_dir / "packages").mkdir(parents=True)
    (config_dir / "configuration.yaml").write_text(CONFIGURATION.format(host=host, port=HA_PORT))
    (config_dir / "secrets.yaml").write_text('open_koppelingen_token: "Bearer demo-token"\n')
    package = (ROOT / "examples/home-assistant/packages/open_koppelingen_voorbeeld.yaml").read_text()
    (config_dir / "packages/open_koppelingen_voorbeeld.yaml").write_text(
        package.replace("MOCK_HOST", f"127.0.0.1:{MOCK_PORT}")
    )
    shutil.copytree(ROOT / "examples/home-assistant/custom_components", config_dir / "custom_components")


async def wait_for_http(session: aiohttp.ClientSession, proc: subprocess.Popen, timeout: int = 600) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"hass stopte met code {proc.returncode}")
        try:
            async with session.get(f"{HA}/api/onboarding") as resp:
                if resp.status == 200:
                    return
        except aiohttp.ClientError:
            pass
        await asyncio.sleep(2)
    raise TimeoutError("Home Assistant kwam niet op")


async def onboard(session: aiohttp.ClientSession) -> str:
    async with session.post(f"{HA}/api/onboarding/users", json={
        "client_id": CLIENT_ID, "name": "Test", "username": "test",
        "password": "rooktest-wachtwoord-123", "language": "nl",
    }) as resp:
        resp.raise_for_status()
        code = (await resp.json())["auth_code"]
    async with session.post(f"{HA}/auth/token", data={
        "grant_type": "authorization_code", "code": code, "client_id": CLIENT_ID,
    }) as resp:
        resp.raise_for_status()
        token = (await resp.json())["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    for step, body in (("core_config", {}), ("analytics", {}),
                       ("integration", {"client_id": CLIENT_ID, "redirect_uri": f"{HA}/?auth_callback=1"})):
        async with session.post(f"{HA}/api/onboarding/{step}", json=body, headers=headers) as resp:
            log(f"onboarding {step}: HTTP {resp.status}")
    return token


async def states(session, headers) -> dict[str, dict]:
    async with session.get(f"{HA}/api/states", headers=headers) as resp:
        resp.raise_for_status()
        return {s["entity_id"]: s for s in await resp.json()}


async def wait_states(session, headers, wanted: dict[str, str | None], timeout: int = 120) -> dict:
    deadline = time.monotonic() + timeout
    while True:
        current = await states(session, headers)
        missing = {e for e in wanted if current.get(e, {}).get("state") in BAD}
        wrong = {e for e, v in wanted.items() if v is not None and e not in missing
                 and current.get(e, {}).get("state") != v}
        if not missing and not wrong:
            return current
        if time.monotonic() > deadline:
            raise AssertionError(f"ontbrekend: {sorted(missing)}; onverwacht: "
                                 f"{ {e: current.get(e, {}).get('state') for e in wrong} }")
        await asyncio.sleep(3)


async def run(keep: bool, host: str) -> None:
    os.environ.setdefault("MOCK_QUIET", "1")
    server = mock_server.make_server("127.0.0.1", MOCK_PORT)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    log(f"mock-server op 127.0.0.1:{MOCK_PORT}")

    config_dir = Path(tempfile.mkdtemp(prefix="ha-smoke-"))
    build_config(config_dir, host)
    hass_bin = shutil.which("hass") or str(Path(sys.executable).with_name("hass"))
    proc = subprocess.Popen([hass_bin, "-c", str(config_dir)], stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    output: list[str] = []
    threading.Thread(target=lambda: output.extend(proc.stdout), daemon=True).start()
    try:
        async with aiohttp.ClientSession() as session:
            await wait_for_http(session, proc)
            token = await onboard(session)
            headers = {"Authorization": f"Bearer {token}"}

            current = await wait_states(session, headers, EXPECTED_STATES)
            for entity in EXPECTED_STATES:
                log(f"OK {entity} = {current[entity]['state']}")
            prices = current["sensor.voorbeeld_prijzen_vandaag"]["attributes"]["prices"]
            assert len(prices) in (92, 96, 100), len(prices)
            assert current["sensor.voorbeeld_stroomprijs_nu"]["attributes"].get("unit_of_measurement") == "EUR/kWh"

            # Config flow van de voorbeeldintegratie, zoals in de UI
            async with session.post(f"{HA}/api/config/config_entries/flow", headers=headers,
                                    json={"handler": "open_koppelingen_voorbeeld"}) as resp:
                resp.raise_for_status()
                flow = await resp.json()
            assert flow["type"] == "form", flow
            async with session.post(f"{HA}/api/config/config_entries/flow/{flow['flow_id']}", headers=headers,
                                    json={"base_url": f"http://127.0.0.1:{MOCK_PORT}/energy/v1",
                                          "token": "fout"}) as resp:
                bad = await resp.json()
            assert bad["errors"] == {"base": "invalid_auth"}, bad
            log("OK config flow weigert foute sleutel")
            async with session.post(f"{HA}/api/config/config_entries/flow/{flow['flow_id']}", headers=headers,
                                    json={"base_url": f"http://127.0.0.1:{MOCK_PORT}/energy/v1",
                                          "token": "demo-token"}) as resp:
                done = await resp.json()
            assert done["type"] == "create_entry", done
            log(f"OK config entry aangemaakt: {done['title']}")
            integration = {
                "sensor.dynamisch_voorbeeld_stroomprijs_nu": None,
                "sensor.dynamisch_voorbeeld_leveringstarief_stroom": "0.26",
                "sensor.dynamisch_voorbeeld_termijnbedrag": "142.0",
            }
            current = await wait_states(session, headers, integration, timeout=60)
            for entity in integration:
                log(f"OK {entity} = {current[entity]['state']}")

            # Webhook: mock -> HA-webhooktrigger -> automatisering
            async with session.post(f"http://127.0.0.1:{MOCK_PORT}/energy/v1/webhooks",
                                    headers={"Authorization": "Bearer demo-token"},
                                    json={"url": f"{HA}/api/webhook/open-koppelingen-demo",
                                          "events": ["prices.published"]}) as resp:
                assert resp.status == 201
            async with session.post(f"http://127.0.0.1:{MOCK_PORT}/_mock/events/prices.published") as resp:
                result = await resp.json()
            assert result["results"][0]["status"] == 200, result
            await asyncio.sleep(2)
            current = await states(session, headers)
            auto = current["automation.voorbeeld_nieuwe_prijzen_via_webhook"]
            assert auto["attributes"].get("last_triggered"), auto
            log("OK webhook-automatisering is afgegaan")
            log("ALLES GESLAAGD")

            if keep:
                (Path(tempfile.gettempdir()) / "ha-smoke-token").write_text(token)
                log(f"HA blijft draaien op {HA} (config {config_dir}); token in /tmp/ha-smoke-token. Ctrl+C stopt.")
                while proc.poll() is None:
                    await asyncio.sleep(5)
    except BaseException:
        log("--- laatste HA-uitvoer ---")
        print("".join(output[-80:]))
        raise
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                proc.kill()
        server.shutdown()
        if not keep:
            shutil.rmtree(config_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--keep", action="store_true", help="HA laten draaien na de test")
    parser.add_argument("--host", default="127.0.0.1", help="adres waarop HA luistert")
    args = parser.parse_args()
    asyncio.run(run(args.keep, args.host))


if __name__ == "__main__":
    main()
