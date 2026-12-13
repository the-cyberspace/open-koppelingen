#!/usr/bin/env python3
"""Mock-server voor de voorbeeld-API's van open-koppelingen.

Serveert twee fictieve API's met nepdata, precies volgens de OpenAPI-specificaties in
``examples/openapi``:

* ``/energy/v1/...``  verbruik, tarieven, dynamische prijzen en webhooks (sleutel nodig)
* ``/waste/v1/...``   afvalkalender als open data (geen sleutel), JSON en iCalendar

Elke API publiceert zijn specificatie op ``<basis-URL>/openapi.json`` (NL API Design Rules).

Alleen de Python-standaardbibliotheek, dus geen installatie nodig::

    python3 examples/mock-server/mock_server.py --port 8080

Omgevingsvariabelen:

* ``MOCK_TOKEN``       toegangssleutel voor de energie-API (standaard ``demo-token``)
* ``MOCK_RATE_LIMIT``  maximaal aantal verzoeken per minuut per client (standaard 120)

Alle data is verzonnen en deterministisch (dezelfde vraag geeft hetzelfde antwoord).
Dit is een demo: niet gebruiken als echte server op internet.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import math
import os
import secrets
import threading
import time
import urllib.request
import uuid
from datetime import date, datetime, timedelta, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from zoneinfo import ZoneInfo

API_VERSION = "1.0.0"
TZ = ZoneInfo("Europe/Amsterdam")
SPEC_DIR = Path(__file__).resolve().parent.parent / "openapi"
# NL API Design Rules (/core/publish-openapi): openapi.json op de basis-URL van elke API
API_SPECS = {
    "/energy/v1/openapi.json": "energie-verbruik-tarieven.openapi.json",
    "/waste/v1/openapi.json": "afvalkalender.openapi.json",
}

WASTE_TYPES = [
    {"id": "gft", "name_nl": "Groente-, fruit- en tuinafval", "name_en": "Organic waste", "container_colour": "green"},
    {"id": "restafval", "name_nl": "Restafval", "name_en": "Residual waste", "container_colour": "grey"},
    {"id": "pmd", "name_nl": "Plastic, metalen verpakkingen en drankkartons", "name_en": "Plastic, metal and drink cartons", "container_colour": "orange"},
    {"id": "papier", "name_nl": "Oud papier en karton", "name_en": "Paper and cardboard", "container_colour": "blue"},
]
# Vaste feestdagen waarop in dit voorbeeld niet wordt opgehaald (maand, dag).
HOLIDAYS = {(1, 1): "Nieuwjaarsdag", (4, 27): "Koningsdag", (12, 25): "Eerste Kerstdag", (12, 26): "Tweede Kerstdag"}


# --------------------------------------------------------------------------- helpers
def local_day_bounds(day: date) -> tuple[datetime, datetime]:
    """Begin en eind van een kalenderdag in Europe/Amsterdam (houdt rekening met zomertijd)."""
    start = datetime(day.year, day.month, day.day, tzinfo=TZ)
    nxt = day + timedelta(days=1)
    end = datetime(nxt.year, nxt.month, nxt.day, tzinfo=TZ)
    return start, end


def intervals(day: date, minutes: int):
    """Opeenvolgende intervallen (lokale tijd) over een dag; 23 of 25 uur bij overgang zomertijd."""
    start, end = local_day_bounds(day)
    cur = start.astimezone(timezone.utc)
    end_utc = end.astimezone(timezone.utc)
    step = timedelta(minutes=minutes)
    while cur < end_utc:
        yield cur.astimezone(TZ), (cur + step).astimezone(TZ)
        cur += step


def iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def seed(*parts: object) -> float:
    """Deterministisch getal tussen 0 en 1 op basis van de invoer."""
    digest = hashlib.sha256("|".join(map(str, parts)).encode()).digest()
    return int.from_bytes(digest[:4], "big") / 2**32


def electricity_price(moment: datetime) -> float:
    """Verzonnen all-in kWh-prijs: goedkoop rond de middag (zon), duur in de avondspits."""
    hour = moment.hour + moment.minute / 60
    base = 0.24
    solar_dip = -0.09 * math.exp(-((hour - 13.5) ** 2) / 6)
    evening_peak = 0.08 * math.exp(-((hour - 18.5) ** 2) / 2)
    morning_peak = 0.04 * math.exp(-((hour - 8) ** 2) / 1.5)
    noise = (seed(moment.date().isoformat(), hour) - 0.5) * 0.02
    return round(base + solar_dip + evening_peak + morning_peak + noise, 5)


def gas_price(day: date) -> float:
    return round(1.25 + (seed("gas", day.isoformat()) - 0.5) * 0.1, 5)


def hourly_usage(moment: datetime, commodity: str) -> tuple[float, float]:
    """Verzonnen verbruik en teruglevering voor één uur."""
    hour = moment.hour
    s = seed(commodity, moment.isoformat())
    if commodity == "gas":
        winter = 1.0 if moment.month in (1, 2, 3, 10, 11, 12) else 0.3
        heating = 0.25 if 6 <= hour <= 22 else 0.08
        return round(heating * winter * (0.7 + 0.6 * s), 3), 0.0
    use = 0.15 + (0.35 if 17 <= hour <= 21 else 0.0) + (0.2 if 7 <= hour <= 8 else 0.0)
    sun = max(0.0, math.sin(math.pi * (hour - 7) / 11)) if 7 <= hour <= 18 else 0.0
    winter_factor = 0.35 if moment.month in (11, 12, 1, 2) else 1.0
    feed_in = 1.2 * sun * winter_factor * (0.6 + 0.4 * s)
    return round(use * (0.8 + 0.4 * s), 3), round(feed_in, 3)


def parse_date(value: str | None, default: date) -> date:
    if value is None or value == "":
        return default
    return date.fromisoformat(value)


def collection_schedule(postal_code: str, start: date, end: date) -> list[dict]:
    """Verzonnen ophaalschema: vaste weekdag per postcodegebied, om de week afwisselend."""
    weekday = int(seed("weekday", postal_code[:4]) * 5)  # 0 = maandag ... 4 = vrijdag
    items: list[dict] = []
    day = start
    while day <= end:
        week = day.isocalendar().week
        kinds: list[str] = []
        if day.weekday() == weekday:
            kinds.append("gft" if week % 2 == 0 else "restafval")
            if week % 2 == 1:
                kinds.append("pmd")
        if day.weekday() == (weekday + 1) % 5 and week % 4 == 1:
            kinds.append("papier")
        for kind in kinds:
            actual, note = day, None
            if (day.month, day.day) in HOLIDAYS:
                note = f"Verschoven vanwege {HOLIDAYS[(day.month, day.day)]}"
                while (actual.month, actual.day) in HOLIDAYS:  # bv. 25 en 26 december
                    actual += timedelta(days=1)
            if start <= actual <= end:
                items.append({"date": actual.isoformat(), "waste_type": kind, "note": note})
        day += timedelta(days=1)
    items.sort(key=lambda c: (c["date"], c["waste_type"]))
    return items


def to_ics(postal_code: str, house_number: int, items: list[dict]) -> str:
    names = {w["id"]: w["name_nl"] for w in WASTE_TYPES}
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//open-koppelingen//mock afvalkalender//NL",
        "CALSCALE:GREGORIAN",
        "X-WR-CALNAME:Afvalkalender (voorbeeld)",
    ]
    for item in items:
        day = date.fromisoformat(item["date"])
        summary = names[item["waste_type"]]
        lines += [
            "BEGIN:VEVENT",
            f"UID:{item['date']}-{item['waste_type']}-{postal_code}-{house_number}@open-koppelingen.example",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{(day + timedelta(days=1)).strftime('%Y%m%d')}",
            f"SUMMARY:{summary}",
        ]
        if item["note"]:
            lines.append(f"DESCRIPTION:{item['note']}")
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def sign_webhook(secret: str, msg_id: str, timestamp: int, body: bytes) -> str:
    """Handtekening volgens Standard Webhooks (https://www.standardwebhooks.com/)."""
    key = base64.b64decode(secret.removeprefix("whsec_"))
    content = f"{msg_id}.{timestamp}.".encode() + body
    digest = hmac.new(key, content, hashlib.sha256).digest()
    return "v1," + base64.b64encode(digest).decode()


class ApiError(Exception):
    def __init__(self, status: int, title: str, detail: str = ""):
        super().__init__(title)
        self.status, self.title, self.detail = status, title, detail


# --------------------------------------------------------------------------- state
class State:
    def __init__(self, token: str, rate_limit: int):
        self.token = token
        self.rate_limit = rate_limit
        self.webhooks: dict[str, dict] = {}
        self.requests: dict[str, list[float]] = {}
        self.deliveries: list[dict] = []
        self.lock = threading.Lock()

    def allow(self, client: str) -> int:
        """Eenvoudig sliding window per client. Geeft 0 terug of het aantal seconden wachten."""
        now = time.monotonic()
        with self.lock:
            window = [t for t in self.requests.get(client, []) if now - t < 60]
            if len(window) >= self.rate_limit:
                self.requests[client] = window
                return max(1, int(60 - (now - window[0])) + 1)
            window.append(now)
            self.requests[client] = window
            return 0


# --------------------------------------------------------------------------- handler
class Handler(BaseHTTPRequestHandler):
    server_version = "open-koppelingen-mock/1.0"
    state: State

    # -- low level -----------------------------------------------------------
    def log_message(self, fmt, *args):  # stiller dan de standaard
        if os.environ.get("MOCK_QUIET") != "1":
            super().log_message(fmt, *args)

    def send(self, status: int, body: bytes = b"", ctype: str = "application/json", extra=None):
        self.send_response(status)
        self.send_header("API-Version", API_VERSION)
        if body or status != 204:
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)

    def send_json(self, status: int, data) -> None:
        self.send(status, json.dumps(data, ensure_ascii=False, indent=2).encode())

    def send_problem(self, err: ApiError, extra=None) -> None:
        body = {"type": "about:blank", "title": err.title, "status": err.status}
        if err.detail:
            body["detail"] = err.detail
        body["instance"] = urlparse(self.path).path
        self.send(err.status, json.dumps(body, ensure_ascii=False).encode(), "application/problem+json", extra)

    # -- routing -------------------------------------------------------------
    def do_GET(self):
        self.dispatch("GET")

    def do_POST(self):
        self.dispatch("POST")

    def do_DELETE(self):
        self.dispatch("DELETE")

    def dispatch(self, method: str) -> None:
        url = urlparse(self.path)
        path = url.path.rstrip("/") or "/"
        query = {k: v[-1] for k, v in parse_qs(url.query).items()}
        try:
            if path == "/" and method == "GET":
                return self.index()
            if path.startswith("/openapi/") and method == "GET":
                return self.spec(path.removeprefix("/openapi/"))
            if path in API_SPECS and method == "GET":
                return self.openapi_json(API_SPECS[path])
            if path.startswith("/energy/v1/"):
                wait = self.state.allow(self.client_address[0])
                if wait:
                    return self.send_problem(
                        ApiError(429, "Te veel verzoeken", f"Probeer het over {wait} seconden opnieuw."),
                        {"Retry-After": str(wait)},
                    )
                self.require_token()
                return self.energy(method, path.removeprefix("/energy/v1"), query)
            if path.startswith("/waste/v1/") and method == "GET":
                return self.waste(path.removeprefix("/waste/v1"), query)
            if path.startswith("/_mock/events/") and method == "POST":
                return self.trigger_event(path.removeprefix("/_mock/events/"))
            if path == "/_mock/deliveries" and method == "GET":
                return self.send_json(200, {"deliveries": self.state.deliveries})
            raise ApiError(404, "Niet gevonden", f"Onbekend pad: {path}")
        except ApiError as err:
            self.send_problem(err)
        except ValueError as err:
            self.send_problem(ApiError(400, "Ongeldige invoer", str(err)))

    def index(self) -> None:
        self.send_json(200, {
            "message": "Mock-server van open-koppelingen. Alle data is verzonnen.",
            "specs": ["/energy/v1/openapi.json", "/waste/v1/openapi.json",
                      "/openapi/energie-verbruik-tarieven.openapi.yaml", "/openapi/afvalkalender.openapi.yaml"],
            "energy": "/energy/v1 (Authorization: Bearer <MOCK_TOKEN>)",
            "waste": "/waste/v1 (open, geen sleutel)",
        })

    def spec(self, name: str) -> None:
        candidate = (SPEC_DIR / name).resolve()
        if candidate.parent != SPEC_DIR or not candidate.is_file():
            raise ApiError(404, "Niet gevonden", "Onbekende specificatie")
        self.send(200, candidate.read_bytes(), "application/yaml")

    def openapi_json(self, name: str) -> None:
        body = (SPEC_DIR / name).read_bytes()
        self.send(200, body, "application/json", {"Access-Control-Allow-Origin": "*"})

    def require_token(self) -> None:
        header = self.headers.get("Authorization", "")
        supplied = header.removeprefix("Bearer ").strip() if header.startswith("Bearer ") else ""
        if not supplied or not hmac.compare_digest(supplied, self.state.token):
            raise ApiError(401, "Niet geautoriseerd", "Geef een geldige sleutel mee: Authorization: Bearer <token>")

    # -- energy ---------------------------------------------------------------
    def energy(self, method: str, path: str, q: dict) -> None:
        today = datetime.now(TZ).date()
        if method == "GET" and path == "/contract":
            return self.send_json(200, {
                "contract_id": "C-000123",
                "product_name": "Dynamisch (voorbeeld)",
                "price_type": "dynamic",
                "start_date": "2026-01-01",
                "end_date": None,
                "monthly_instalment": {"amount": 142.0, "currency": "EUR"},
                "commodities": ["electricity", "gas"],
            })
        if method == "GET" and path == "/tariffs":
            day = parse_date(q.get("date"), today)
            return self.send_json(200, {
                "valid_on": day.isoformat(),
                "currency": "EUR",
                "components": [
                    {"component": "delivery", "commodity": "electricity", "unit": "EUR/kWh", "amount": 0.26, "vat_included": True},
                    {"component": "feed_in", "commodity": "electricity", "unit": "EUR/kWh", "amount": 0.07, "vat_included": True},
                    {"component": "fixed_supply", "commodity": "electricity", "unit": "EUR/month", "amount": 6.95, "vat_included": True},
                    {"component": "delivery", "commodity": "gas", "unit": "EUR/m3", "amount": 1.29, "vat_included": True},
                    {"component": "fixed_supply", "commodity": "gas", "unit": "EUR/month", "amount": 6.95, "vat_included": True},
                ],
            })
        if method == "GET" and path == "/prices":
            day = parse_date(q.get("date"), today)
            commodity = q.get("commodity", "electricity")
            if commodity not in ("electricity", "gas"):
                raise ApiError(400, "Ongeldige invoer", "commodity moet electricity of gas zijn")
            if day > today + timedelta(days=1):
                raise ApiError(404, "Niet gevonden", "Prijzen zijn nog niet bekend voor deze datum")
            if commodity == "gas":
                start, end = local_day_bounds(day)
                prices = [{"start": iso(start), "end": iso(end), "price": gas_price(day)}]
                return self.send_json(200, {"date": day.isoformat(), "commodity": "gas", "unit": "EUR/m3",
                                            "interval_minutes": 1440, "vat_included": True, "prices": prices})
            prices = [{"start": iso(s), "end": iso(e), "price": electricity_price(s)} for s, e in intervals(day, 15)]
            return self.send_json(200, {"date": day.isoformat(), "commodity": "electricity", "unit": "EUR/kWh",
                                        "interval_minutes": 15, "vat_included": True, "prices": prices})
        if method == "GET" and path == "/usage":
            if "from" not in q or "to" not in q:
                raise ApiError(400, "Ongeldige invoer", "from en to zijn verplicht")
            first, last = date.fromisoformat(q["from"]), date.fromisoformat(q["to"])
            if last < first or (last - first).days > 31:
                raise ApiError(400, "Ongeldige invoer", "to moet na from liggen, maximaal 31 dagen")
            resolution = q.get("resolution", "day")
            commodity = q.get("commodity", "electricity")
            if resolution not in ("hour", "day") or commodity not in ("electricity", "gas"):
                raise ApiError(400, "Ongeldige invoer", "resolution = hour|day, commodity = electricity|gas")
            data = []
            day = first
            while day <= last:
                hours = [(s, e, *hourly_usage(s, commodity)) for s, e in intervals(day, 60)]
                if resolution == "hour":
                    data += [self._usage_point(s, e, c, f, commodity) for s, e, c, f in hours]
                else:
                    start, end = local_day_bounds(day)
                    data.append(self._usage_point(start, end, sum(h[2] for h in hours), sum(h[3] for h in hours), commodity))
                day += timedelta(days=1)
            return self.send_json(200, {"commodity": commodity, "unit": "kWh" if commodity == "electricity" else "m3",
                                        "resolution": resolution, "data": data})
        if path == "/webhooks" and method == "GET":
            subs = [{k: v for k, v in s.items() if k != "secret"} for s in self.state.webhooks.values()]
            return self.send_json(200, {"webhooks": subs})
        if path == "/webhooks" and method == "POST":
            body = self._read_json()
            url, events = body.get("url"), body.get("events")
            valid = {"tariffs.changed", "prices.published"}
            if not isinstance(url, str) or not url.startswith(("http://", "https://")):
                raise ApiError(400, "Ongeldige invoer", "url moet een http(s)-adres zijn")
            if not isinstance(events, list) or not events or not set(events) <= valid:
                raise ApiError(400, "Ongeldige invoer", f"events moet een niet-lege lijst zijn uit {sorted(valid)}")
            sub = {
                "id": "wh_" + uuid.uuid4().hex[:12],
                "url": url,
                "events": events,
                "created_at": iso(datetime.now(TZ)),
                "secret": "whsec_" + base64.b64encode(secrets.token_bytes(24)).decode(),
            }
            self.state.webhooks[sub["id"]] = sub
            return self.send_json(201, sub)
        if path.startswith("/webhooks/") and method == "DELETE":
            webhook_id = path.removeprefix("/webhooks/")
            if not (webhook_id.startswith("wh_") and len(webhook_id) == 15
                    and all(c in "0123456789abcdef" for c in webhook_id[3:])):
                raise ApiError(400, "Ongeldige invoer", "webhookId heeft de vorm wh_ plus 12 hexadecimale tekens")
            if self.state.webhooks.pop(webhook_id, None) is None:
                raise ApiError(404, "Niet gevonden", "Onbekende webhook")
            return self.send(204)
        raise ApiError(404, "Niet gevonden", f"Onbekend pad: {path}")

    @staticmethod
    def _usage_point(start, end, consumption, feed_in, commodity) -> dict:
        point = {"start": iso(start), "end": iso(end), "consumption": round(consumption, 3)}
        if commodity == "electricity":
            point["feed_in"] = round(feed_in, 3)
        return point

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError as err:
            raise ApiError(400, "Ongeldige invoer", f"Geen geldige JSON: {err}") from err
        if not isinstance(data, dict):
            raise ApiError(400, "Ongeldige invoer", "Verwacht een JSON-object")
        return data

    # -- waste ----------------------------------------------------------------
    def waste(self, path: str, q: dict) -> None:
        if path == "/waste-types":
            return self.send_json(200, {"waste_types": WASTE_TYPES})
        if path in ("/collections", "/collection-calendar"):
            postal_code = q.get("postalCode", "")
            if len(postal_code) != 6 or not (postal_code[:4].isdigit() and postal_code[0] != "0"
                                             and postal_code[4:].isalpha() and postal_code[4:].isupper()):
                raise ApiError(400, "Ongeldige invoer", "postalCode moet de vorm 1234AB hebben")
            try:
                house_number = int(q.get("houseNumber", ""))
            except ValueError as err:
                raise ApiError(400, "Ongeldige invoer", "houseNumber moet een getal zijn") from err
            if house_number < 1:
                raise ApiError(400, "Ongeldige invoer", "houseNumber moet 1 of hoger zijn")
            if postal_code == "9999ZZ":  # vast testgeval voor een onbekend adres
                raise ApiError(404, "Niet gevonden", "Dit adres valt niet binnen het inzamelgebied")
            today = datetime.now(TZ).date()
            first = parse_date(q.get("from"), today)
            last = parse_date(q.get("to"), first + timedelta(weeks=8))
            if last < first or (last - first).days > 366:
                raise ApiError(400, "Ongeldige invoer", "to moet na from liggen, maximaal 1 jaar")
            items = collection_schedule(postal_code, first, last)
            if path == "/collection-calendar":
                return self.send(200, to_ics(postal_code, house_number, items).encode(), "text/calendar; charset=utf-8")
            suffix = q.get("houseNumberSuffix") or None
            return self.send_json(200, {
                "address": {"postal_code": postal_code, "house_number": house_number, "house_number_suffix": suffix},
                "collections": items,
            })
        raise ApiError(404, "Niet gevonden", f"Onbekend pad: {path}")

    # -- webhooks (alleen voor demo's) ---------------------------------------
    def trigger_event(self, event_type: str) -> None:
        if event_type not in ("tariffs.changed", "prices.published"):
            raise ApiError(400, "Ongeldige invoer", "Onbekend event")
        tomorrow = datetime.now(TZ).date() + timedelta(days=1)
        event = {
            "id": "evt_" + uuid.uuid4().hex[:12],
            "type": event_type,
            "created_at": iso(datetime.now(TZ)),
            "data": {"date": tomorrow.isoformat()} if event_type == "prices.published" else {"valid_from": tomorrow.isoformat()},
        }
        body = json.dumps(event).encode()
        results = []
        for sub in list(self.state.webhooks.values()):
            if event_type not in sub["events"]:
                continue
            ts = int(time.time())
            headers = {
                "Content-Type": "application/json",
                "webhook-id": event["id"],
                "webhook-timestamp": str(ts),
                "webhook-signature": sign_webhook(sub["secret"], event["id"], ts, body),
            }
            req = urllib.request.Request(sub["url"], data=body, headers=headers, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=5) as resp:
                    status = resp.status
            except Exception as err:  # noqa: BLE001 - demo: fout alleen rapporteren
                status = getattr(err, "code", None) or 0
            results.append({"webhook_id": sub["id"], "status": status})
        self.state.deliveries.append({"event": event, "results": results})
        self.send_json(202, {"event": event, "results": results})


def make_server(host: str = "127.0.0.1", port: int = 8080, token: str | None = None,
                rate_limit: int | None = None) -> ThreadingHTTPServer:
    state = State(token or os.environ.get("MOCK_TOKEN", "demo-token"),
                  rate_limit or int(os.environ.get("MOCK_RATE_LIMIT", "120")))
    handler = type("BoundHandler", (Handler,), {"state": state})
    return ThreadingHTTPServer((host, port), handler)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--host", default="127.0.0.1", help="adres om op te luisteren (standaard 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    server = make_server(args.host, args.port)
    print(f"Mock-server draait op http://{args.host}:{args.port}/ (Ctrl+C om te stoppen)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
