"""De voorbeeld-specificaties moeten geldige OpenAPI 3.1 zijn."""

import pytest
from openapi_spec_validator import validate as validate_spec

from conftest import SPECS


@pytest.mark.parametrize("name", sorted(SPECS))
def test_spec_is_valid_openapi_31(specs, name):
    assert specs[name]["openapi"].startswith("3.1")
    validate_spec(specs[name])


@pytest.mark.parametrize("name", sorted(SPECS))
def test_every_operation_has_id_and_api_version_header(specs, name):
    for path, item in specs[name]["paths"].items():
        for method, op in item.items():
            assert "operationId" in op, f"{method} {path} mist operationId"
            ok = op["responses"].get("200") or op["responses"].get("201") or op["responses"].get("204")
            assert ok and "API-Version" in ok.get("headers", {}), f"{method} {path} mist API-Version"


@pytest.mark.parametrize("name", sorted(SPECS))
def test_json_copy_in_sync_with_yaml(specs, name):
    """De mock-server leest de JSON-kopie; die moet gelijk zijn aan de YAML-bron."""
    import json
    copy = json.loads(SPECS[name].with_suffix(".json").read_text(encoding="utf-8"))
    assert copy == specs[name], "draai: python tools/openapi_naar_json.py"
