"""Hulpfuncties: HTTP-verzoeken en validatie van responses tegen de OpenAPI-specificatie."""

from __future__ import annotations

import json
import urllib.error
import urllib.request

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

TOKEN = {"Authorization": "Bearer demo-token"}


def request(url: str, method: str = "GET", headers: dict | None = None, body: dict | None = None):
    data = json.dumps(body).encode() if body is not None else None
    hdrs = dict(headers or {})
    if data is not None:
        hdrs["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers), err.read()


def response_schema(spec: dict, path: str, method: str, status: int, media: str) -> dict:
    """Zoek het schema voor (pad, methode, status, mediatype) op, ook via components/responses."""
    op = spec["paths"][path][method.lower()]
    response = op["responses"][str(status)]
    if "$ref" in response:
        name = response["$ref"].rsplit("/", 1)[-1]
        response = spec["components"]["responses"][name]
    return response["content"][media]["schema"]


def validate(spec: dict, schema: dict, instance) -> None:
    """Valideer met JSON Schema 2020-12 (het dialect van OpenAPI 3.1), inclusief $refs."""
    wrapped = {"$ref": "urn:spec#/__schema__"}
    spec_with = dict(spec, __schema__=schema)
    registry = Registry().with_resource("urn:spec", Resource.from_contents(spec_with, default_specification=DRAFT202012))
    validator = Draft202012Validator(wrapped, registry=registry, format_checker=FormatChecker())
    validator.validate(instance)
