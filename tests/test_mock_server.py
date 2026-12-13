"""Alle endpoints van de mock-server, gecontroleerd tegen de OpenAPI-specificaties."""

import json
from datetime import date, datetime, timedelta

import pytest

import mock_server
from helpers import TOKEN, request, response_schema, validate

TODAY = datetime.now(mock_server.TZ).date()


def get_json(spec, base, prefix, path, query="", status=200, headers=TOKEN, media="application/json"):
    code, hdrs, body = request(f"{base}{prefix}{path}{query}", headers=headers)
    assert code == status, body
    assert hdrs["API-Version"] == spec["info"]["version"]
    assert hdrs["Content-Type"].startswith(media)
    data = json.loads(body)
    validate(spec, response_schema(spec, path, "GET", status, media), data)
    return data


# ------------------------------------------------------------------ energie
def test_contract(mock, specs):
    data = get_json(specs["energy"], mock, "/energy/v1", "/contract")
    assert data["monthly_instalment"]["currency"] == "EUR"


def test_tariffs(mock, specs):
    data = get_json(specs["energy"], mock, "/energy/v1", "/tariffs", "?date=2026-12-13")
    assert data["valid_on"] == "2026-12-13"
    assert any(c["component"] == "delivery" for c in data["components"])


@pytest.mark.parametrize(
    ("day", "count"),
    [("2026-12-13", 96), ("2026-03-29", 92), ("2026-10-25", 100)],  # normaal, zomertijd in, zomertijd uit
)
def test_prices_quarter_hours_handle_dst(mock, specs, day, count):
    data = get_json(specs["energy"], mock, "/energy/v1", "/prices", f"?date={day}")
    assert data["interval_minutes"] == 15
    assert len(data["prices"]) == count
    starts = [datetime.fromisoformat(p["start"]) for p in data["prices"]]
    assert starts == sorted(starts)
    assert all(p["start"] != p["end"] for p in data["prices"])


def test_prices_gas(mock, specs):
    data = get_json(specs["energy"], mock, "/energy/v1", "/prices", "?commodity=gas&date=2026-12-13")
    assert data["unit"] == "EUR/m3" and len(data["prices"]) == 1


def test_prices_future_is_404_problem(mock, specs):
    future = (TODAY + timedelta(days=5)).isoformat()
    get_json(specs["energy"], mock, "/energy/v1", "/prices", f"?date={future}", status=404,
             media="application/problem+json")


@pytest.mark.parametrize(("resolution", "count"), [("day", 7), ("hour", 7 * 24)])
def test_usage(mock, specs, resolution, count):
    data = get_json(specs["energy"], mock, "/energy/v1", "/usage",
                    f"?from=2026-12-01&to=2026-12-07&resolution={resolution}")
    assert len(data["data"]) == count
    assert all(p["consumption"] >= 0 and p["feed_in"] >= 0 for p in data["data"])


def test_usage_day_equals_sum_of_hours(mock):
    q = "?from=2026-12-02&to=2026-12-02"
    _, _, day = request(f"{mock}/energy/v1/usage{q}&resolution=day", headers=TOKEN)
    _, _, hours = request(f"{mock}/energy/v1/usage{q}&resolution=hour", headers=TOKEN)
    total = sum(p["consumption"] for p in json.loads(hours)["data"])
    assert json.loads(day)["data"][0]["consumption"] == pytest.approx(total, abs=0.01)


def test_usage_validation(mock, specs):
    get_json(specs["energy"], mock, "/energy/v1", "/usage", "?from=2026-12-01&to=2026-11-01",
             status=400, media="application/problem+json")


def test_energy_requires_token(mock, specs):
    for headers in ({}, {"Authorization": "Bearer fout"}):
        get_json(specs["energy"], mock, "/energy/v1", "/contract", status=401, headers=headers,
                 media="application/problem+json")


def test_rate_limit_returns_429_with_retry_after(monkeypatch, specs):
    monkeypatch.setenv("MOCK_QUIET", "1")
    server = mock_server.make_server("127.0.0.1", 0, token="demo-token", rate_limit=2)
    import threading
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % server.server_address[1]
    try:
        for _ in range(2):
            assert request(f"{base}/energy/v1/contract", headers=TOKEN)[0] == 200
        code, hdrs, body = request(f"{base}/energy/v1/contract", headers=TOKEN)
        assert code == 429 and int(hdrs["Retry-After"]) > 0
        validate(specs["energy"], response_schema(specs["energy"], "/contract", "GET", 429,
                                                  "application/problem+json"), json.loads(body))
    finally:
        server.shutdown()
        server.server_close()


def test_webhook_crud(mock, specs):
    spec = specs["energy"]
    code, _, body = request(f"{mock}/energy/v1/webhooks", "POST", TOKEN,
                            {"url": "https://example.org/hook", "events": ["prices.published"]})
    assert code == 201
    created = json.loads(body)
    validate(spec, response_schema(spec, "/webhooks", "POST", 201, "application/json"), created)
    assert created["secret"].startswith("whsec_")
    listed = get_json(spec, mock, "/energy/v1", "/webhooks")
    assert [w["id"] for w in listed["webhooks"]] == [created["id"]]
    assert "secret" not in listed["webhooks"][0]
    assert request(f"{mock}/energy/v1/webhooks/{created['id']}", "DELETE", TOKEN)[0] == 204
    assert request(f"{mock}/energy/v1/webhooks/{created['id']}", "DELETE", TOKEN)[0] == 404
    assert request(f"{mock}/energy/v1/webhooks/onzin", "DELETE", TOKEN)[0] == 400


def test_webhook_rejects_bad_events(mock):
    code, hdrs, _ = request(f"{mock}/energy/v1/webhooks", "POST", TOKEN,
                            {"url": "https://example.org/hook", "events": ["onbekend"]})
    assert code == 400 and hdrs["Content-Type"].startswith("application/problem+json")


# ------------------------------------------------------------------ afval
def test_waste_types(mock, specs):
    data = get_json(specs["waste"], mock, "/waste/v1", "/waste-types", headers={})
    assert {w["id"] for w in data["waste_types"]} == {"gft", "restafval", "pmd", "papier"}


def test_collections(mock, specs):
    data = get_json(specs["waste"], mock, "/waste/v1", "/collections",
                    "?postalCode=1234AB&houseNumber=1&from=2026-12-01&to=2026-12-31", headers={})
    dates = [c["date"] for c in data["collections"]]
    assert dates == sorted(dates) and len(dates) >= 4
    assert all("2026-12-01" <= d <= "2026-12-31" for d in dates)


def test_collections_holiday_is_moved():
    items = mock_server.collection_schedule("1234AB", date(2026, 1, 1), date(2027, 12, 31))
    holidays = {f"{y}-{m:02d}-{d:02d}" for y in (2026, 2027) for (m, d) in mock_server.HOLIDAYS}
    assert not {i["date"] for i in items} & holidays
    assert any(i["note"] for i in items)


@pytest.mark.parametrize(
    ("query", "status"),
    [("?postalCode=1234ab&houseNumber=1", 400), ("?postalCode=0123AB&houseNumber=1", 400),
     ("?postalCode=1234AB&houseNumber=x", 400), ("?postalCode=9999ZZ&houseNumber=1", 404)],
)
def test_collections_errors(mock, specs, query, status):
    get_json(specs["waste"], mock, "/waste/v1", "/collections", query, status=status, headers={},
             media="application/problem+json")


def test_collections_ics(mock):
    code, hdrs, body = request(f"{mock}/waste/v1/collection-calendar?postalCode=1234AB&houseNumber=1"
                               "&from=2026-12-01&to=2026-12-31")
    assert code == 200 and hdrs["Content-Type"].startswith("text/calendar")
    text = body.decode()
    assert text.startswith("BEGIN:VCALENDAR\r\n") and text.endswith("END:VCALENDAR\r\n")
    assert text.count("BEGIN:VEVENT") == text.count("END:VEVENT") >= 4
    assert "DTSTART;VALUE=DATE:202612" in text


@pytest.mark.parametrize(("api", "name"), [("energy", "energie-verbruik-tarieven"), ("waste", "afvalkalender")])
def test_openapi_json_at_base_url(mock, specs, api, name):
    """NL API Design Rules /core/publish-openapi: openapi.json zonder sleutel, CORS open."""
    code, hdrs, body = request(f"{mock}/{api}/v1/openapi.json")
    assert code == 200 and hdrs["Access-Control-Allow-Origin"] == "*"
    assert json.loads(body) == specs[api]


def test_problem_details_always_have_detail(mock):
    for url in (f"{mock}/energy/v1/contract", f"{mock}/waste/v1/collections?postalCode=x&houseNumber=1",
                f"{mock}/bestaat-niet"):
        problem = json.loads(request(url)[2])
        assert {"status", "title", "detail"} <= problem.keys()


def test_specs_are_served(mock):
    code, hdrs, body = request(f"{mock}/openapi/afvalkalender.openapi.yaml")
    assert code == 200 and b"openapi: 3.1.0" in body
    assert request(f"{mock}/openapi/../mock-server/mock_server.py")[0] == 404


def test_unknown_path_is_problem(mock):
    code, hdrs, body = request(f"{mock}/bestaat-niet")
    assert code == 404 and json.loads(body)["status"] == 404
