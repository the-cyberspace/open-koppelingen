# Bijdragen aan open-koppelingen

*English below.*

Fijn dat je wilt bijdragen! Alles is welkom: een organisatie voorstellen, een reactie melden, een
fout verbeteren, een goed voorbeeld toevoegen of de code verbeteren.

## Manieren om bij te dragen

| Wat | Hoe |
|---|---|
| Een organisatie voorstellen of een verzoek melden | [Issue "Organisatie voorstellen"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=organisatie-voorstellen.yml) |
| Een reactie van een organisatie delen | [Issue "Reactie melden"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=reactie-melden.yml) |
| Tekst, voorbeelden of code verbeteren | [Issue "Verbetering"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=verbetering.yml) of direct een pull request |

## Afspraken

- **Toon:** positief, uitnodigend en feitelijk. Nooit beschuldigend naar organisaties.
- **Bronnen:** elke bewering over een organisatie, API, licentie of wet heeft een link naar een
  officiële bron (de eigen site van de organisatie, eur-lex.europa.eu, wetten.overheid.nl,
  rijksoverheid.nl, autoriteitpersoonsgegevens.nl, ...). Geen geruchten of aannames.
- **Privacy:** geen persoonsgegevens in issues, pull requests of de tracker: geen namen van
  medewerkers, e-mailadressen, klantnummers, adressen of volledige e-mails. Vat samen in je eigen
  woorden.
- **Juridisch:** we geven geen juridisch advies; formuleer voorzichtig en verwijs naar de bron.
- **Taal:** Nederlands is de hoofdtaal; Engelse vertalingen van kernpagina's staan in `docs/en/`.
  Gebruik "Marketplace" voor de Home Assistant Marketplace.

## Lokaal werken

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt -r requirements-docs.txt
pytest                      # tests van specificaties, mock-server en webhooks
mkdocs serve                # website op http://127.0.0.1:8000
python tools/openapi_naar_json.py   # na een wijziging aan een OpenAPI-specificatie
```

De CI controleert daarnaast Markdown-opmaak, links, de OpenAPI-specificaties (Spectral en de
ADR-checker) en draait een rooktest in een echte Home Assistant.

## Pull requests

1. Maak een branch, houd de wijziging klein en beschrijf waarom.
2. Werk zo nodig `CHANGELOG.md` bij.
3. Zorg dat de CI groen is.

Door bij te dragen ga je ermee akkoord dat je bijdrage onder de licenties van dit project valt:
CC BY 4.0 voor inhoud en MIT voor code. Lees ook de [gedragscode](CODE_OF_CONDUCT.md).

---

## Contributing (English)

Thank you for contributing! You can suggest an organisation, report a response, fix an error, add a
good example or improve the code, using the issue templates above or a pull request.

Ground rules: keep the tone positive, inviting and factual; back every claim with a link to an
official source; never post personal data (names of staff, email addresses, customer numbers,
full emails); do not give legal advice. Dutch is the main language; English versions of core pages
live in `docs/en/`.

Run `pytest` and `mkdocs serve` locally (see above). By contributing you agree that your
contribution is licensed under CC BY 4.0 (content) and MIT (code), and you agree to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
