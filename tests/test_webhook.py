"""Webhooks: de mock ondertekent, de voorbeeld-ontvanger controleert (Standard Webhooks)."""

import base64
import json
import time

import pytest

import mock_server
import ontvanger
from helpers import TOKEN, request

SECRET = "whsec_" + base64.b64encode(b"0123456789abcdef0123456789").decode()


def signed(body: bytes, ts: int | None = None, msg_id: str = "evt_1"):
    ts = ts or int(time.time())
    return {"webhook-id": msg_id, "webhook-timestamp": str(ts),
            "webhook-signature": mock_server.sign_webhook(SECRET, msg_id, ts, body)}


def test_verify_accepts_valid_signature():
    body = b'{"type": "prices.published"}'
    ontvanger.verify(SECRET, signed(body), body)


@pytest.mark.parametrize("mutation", ["body", "old", "missing"])
def test_verify_rejects_invalid(mutation):
    body = b'{"type": "prices.published"}'
    headers = signed(body, ts=int(time.time()) - 3600 if mutation == "old" else None)
    if mutation == "body":
        body = body.replace(b"prices", b"tariffs")
    if mutation == "missing":
        headers.pop("webhook-signature")
    with pytest.raises(ontvanger.InvalidSignature):
        ontvanger.verify(SECRET, headers, body)


def test_end_to_end_delivery(mock, receiver_factory):
    # 1. abonnement aanmaken bij de "organisatie" (mock); geheim komt eenmalig terug
    hook_url_placeholder = "http://127.0.0.1:1/"  # wordt hieronder vervangen
    code, _, body = request(f"{mock}/energy/v1/webhooks", "POST", TOKEN,
                            {"url": hook_url_placeholder, "events": ["prices.published"]})
    assert code == 201
    sub = json.loads(body)
    # 2. ontvanger starten met dat geheim en het abonnement naar de ontvanger laten wijzen
    receiver = receiver_factory(sub["secret"])
    request(f"{mock}/energy/v1/webhooks/{sub['id']}", "DELETE", TOKEN)
    code, _, body = request(f"{mock}/energy/v1/webhooks", "POST", TOKEN,
                            {"url": f"http://127.0.0.1:{receiver.server_address[1]}/",
                             "events": ["prices.published"]})
    sub = json.loads(body)
    receiver.RequestHandlerClass.secret = sub["secret"]
    # 3. event laten afgaan: ontvanger moet 204 geven en het event hebben
    code, _, body = request(f"{mock}/_mock/events/prices.published", "POST")
    assert code == 202
    assert json.loads(body)["results"] == [{"webhook_id": sub["id"], "status": 204}]
    assert receiver.RequestHandlerClass.received[0]["type"] == "prices.published"


def test_receiver_rejects_wrong_secret(mock, receiver_factory):
    receiver = receiver_factory("whsec_" + base64.b64encode(b"verkeerd-geheim-1234567890").decode())
    request(f"{mock}/energy/v1/webhooks", "POST", TOKEN,
            {"url": f"http://127.0.0.1:{receiver.server_address[1]}/", "events": ["tariffs.changed"]})
    _, _, body = request(f"{mock}/_mock/events/tariffs.changed", "POST")
    assert json.loads(body)["results"][0]["status"] == 401
    assert receiver.RequestHandlerClass.received == []
