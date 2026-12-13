#!/usr/bin/env python3
"""Zet de OpenAPI-specificaties (YAML, de bron) om naar JSON voor de mock-server.

De NL API Design Rules vragen een ``openapi.json`` op de basis-URL van de API. De mock-server
gebruikt alleen de standaardbibliotheek en leest daarom de JSON-versie. Draai dit script na
elke wijziging aan een YAML-specificatie; de tests controleren dat beide gelijk zijn::

    python tools/openapi_naar_json.py
"""

import json
from pathlib import Path

import yaml

SPEC_DIR = Path(__file__).resolve().parent.parent / "examples" / "openapi"


def main() -> None:
    for source in sorted(SPEC_DIR.glob("*.openapi.yaml")):
        target = source.with_suffix(".json")
        data = yaml.safe_load(source.read_text(encoding="utf-8"))
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{source.name} -> {target.name}")


if __name__ == "__main__":
    main()
