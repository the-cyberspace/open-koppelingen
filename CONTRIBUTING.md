# Contributing to open-koppelingen

*Nederlandse versie: [CONTRIBUTING.nl.md](CONTRIBUTING.nl.md).*

Thank you for contributing! Everything is welcome: suggesting an organisation, reporting a
response, fixing an error, adding a good example or improving the code. Issues and pull requests
may be written in English or Dutch.

## Ways to contribute

| What | How |
|---|---|
| Suggest an organisation or report a request you sent | [Issue "Suggest an organisation"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=organisatie-voorstellen.yml) |
| Share a response from an organisation | [Issue "Report a response"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=reactie-melden.yml) |
| Improve text, examples or code | [Issue "Improvement"](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=verbetering.yml) or a pull request straight away |

## Ground rules

- **Tone:** positive, inviting and factual. Never accusatory towards organisations.
- **Sources:** every claim about an organisation, API, licence or law links to an official source
  (the organisation's own site, eur-lex.europa.eu, wetten.overheid.nl, rijksoverheid.nl,
  autoriteitpersoonsgegevens.nl, ...). No rumours or assumptions.
- **Privacy:** no personal data in issues, pull requests or the tracker: no names of staff, email
  addresses, customer numbers, addresses or full emails. Summarise in your own words.
- **Legal:** we do not give legal advice; phrase things carefully and refer to the source.
- **Language:** on the website Dutch is the main language, because the first audience is the
  Netherlands; English versions of the core pages live in `docs/en/`. Everything on GitHub itself
  (README, templates, commit and release texts) is in English. Use "Marketplace" for the Home
  Assistant Marketplace.

## Working locally

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt -r requirements-docs.txt
pytest                      # tests for the specifications, the mock server and webhooks
mkdocs serve                # website on http://127.0.0.1:8000
python tools/openapi_naar_json.py   # after changing an OpenAPI specification
```

CI also checks Markdown formatting, links, the OpenAPI specifications (Spectral and the ADR
checker) and runs a smoke test in a real Home Assistant.

## Pull requests

1. Create a branch, keep the change small and explain why.
2. Update `CHANGELOG.md` if needed.
3. Make sure CI is green.

By contributing you agree that your contribution is licensed under the licences of this project:
CC BY 4.0 for content and MIT for code. Please also read the [Code of Conduct](CODE_OF_CONDUCT.md).
