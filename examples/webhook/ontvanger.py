#!/usr/bin/env python3
"""Voorbeeld-ontvanger voor ondertekende webhooks (Standard Webhooks).

Controleert de handtekening van elk binnenkomend bericht en stuurt geldige berichten
optioneel door naar een Home Assistant-webhook (bijvoorbeeld op je eigen netwerk)::

    WEBHOOK_SECRET=whsec_... \\
    HA_WEBHOOK_URL=http://homeassistant.local:8123/api/webhook/open-koppelingen-demo \\
    python3 examples/webhook/ontvanger.py --port 8090

Waarom een tussenstap? Een Home Assistant-webhooktrigger controleert zelf geen
handtekeningen; het geheime webhook-ID is daar de beveiliging. Met deze ontvanger weet je
zeker dat een bericht echt van de organisatie komt en niet is aangepast of herhaald.

Alleen de Python-standaardbibliotheek.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOLERANCE_SECONDS = 5 * 60


class InvalidSignature(Exception):
    pass


def verify(secret: str, headers: dict[str, str], body: bytes, now: float | None = None) -> None:
    """Controleer een bericht volgens https://www.standardwebhooks.com/ (gooit InvalidSignature)."""
    msg_id = headers.get("webhook-id")
    timestamp = headers.get("webhook-timestamp")
    signatures = headers.get("webhook-signature")
    if not (msg_id and timestamp and signatures):
        raise InvalidSignature("ontbrekende webhook-headers")
    try:
        ts = int(timestamp)
    except ValueError as err:
        raise InvalidSignature("ongeldige timestamp") from err
    if abs((now or time.time()) - ts) > TOLERANCE_SECONDS:
        raise InvalidSignature("timestamp te oud of in de toekomst (mogelijke herhaling)")
    key = base64.b64decode(secret.removeprefix("whsec_"))
    expected = base64.b64encode(
        hmac.new(key, f"{msg_id}.{ts}.".encode() + body, hashlib.sha256).digest()
    ).decode()
    # De header kan meerdere handtekeningen bevatten (bij het roteren van geheimen).
    for candidate in signatures.split():
        version, _, sig = candidate.partition(",")
        if version == "v1" and hmac.compare_digest(sig, expected):
            return
    raise InvalidSignature("handtekening klopt niet")


class Receiver(BaseHTTPRequestHandler):
    secret = ""
    forward_url: str | None = None
    seen: set[str] = set()
    received: list[dict] = []

    def log_message(self, fmt, *args):
        if os.environ.get("MOCK_QUIET") != "1":
            super().log_message(fmt, *args)

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        headers = {k.lower(): v for k, v in self.headers.items()}
        try:
            verify(self.secret, headers, body)
        except InvalidSignature as err:
            self.send_response(401)
            self.end_headers()
            self.wfile.write(str(err).encode())
            return
        msg_id = headers["webhook-id"]
        if msg_id not in self.seen:  # dubbele bezorging negeren
            self.seen.add(msg_id)
            event = json.loads(body)
            self.received.append(event)
            if self.forward_url:
                req = urllib.request.Request(self.forward_url, data=body,
                                             headers={"Content-Type": "application/json"}, method="POST")
                urllib.request.urlopen(req, timeout=5).close()
        self.send_response(204)
        self.end_headers()


def make_receiver(secret: str, host: str = "127.0.0.1", port: int = 8090,
                  forward_url: str | None = None) -> ThreadingHTTPServer:
    handler = type("BoundReceiver", (Receiver,), {
        "secret": secret, "forward_url": forward_url, "seen": set(), "received": [],
    })
    return ThreadingHTTPServer((host, port), handler)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8090)
    args = parser.parse_args()
    secret = os.environ.get("WEBHOOK_SECRET")
    if not secret:
        raise SystemExit("Zet WEBHOOK_SECRET (het geheim dat je bij het aanmaken van de webhook kreeg)")
    server = make_receiver(secret, args.host, args.port, os.environ.get("HA_WEBHOOK_URL"))
    print(f"Ontvanger luistert op http://{args.host}:{args.port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
