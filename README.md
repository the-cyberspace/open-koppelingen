# Open koppelingen

**Open APIs for the open smart home.**

**[Nederlandse versie / Dutch website](https://the-cyberspace.github.io/open-koppelingen/)**: the website is in
Dutch first, with the core pages also [in English](https://the-cyberspace.github.io/open-koppelingen/en/).

[![CI](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/ci.yml/badge.svg)](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/ci.yml)
[![Website](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/pages.yml/badge.svg)](https://the-cyberspace.github.io/open-koppelingen/)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)

More and more people use software such as [Home Assistant](https://www.home-assistant.io/) at home to
save energy, remember the waste collection day or see when electricity is cheap and green. That
works best when organisations offer their data through an **open, documented interface (API)**.
**Open koppelingen** ("open connections") helps with that: proposals per sector, guidelines for a
good API, the legal background, request templates and working examples.

The project started in the Netherlands, so the first audience is Dutch and most website pages are
in Dutch. The core pages are available in English (see [below](#whats-inside)).

## What it looks like

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/voorbeeld-dashboard-dark.png">
  <img alt="Home Assistant dashboard (Dutch interface) with sensors from the example APIs: current electricity price, cheapest quarter-hour, delivery tariff, monthly instalment, yesterday&#39;s usage and feed-in, and the waste collection calendar with the next collection days. All data is fictitious." src="docs/images/voorbeeld-dashboard-light.png">
</picture>

*A real Home Assistant (2026.12) showing data from this project's example APIs (fictitious data,
Dutch interface).* Left: what an energy supplier can offer (current price, cheapest quarter-hour,
tariff, usage). Right: a waste collection calendar as open data, with a reminder the evening
before. You can run exactly this example yourself, see [Examples](#examples).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/schema-open-apis-en-dark.png">
  <img alt="Schema: an organisation offers a documented open API with customer consent, webhooks and an open licence; Home Assistant, apps, researchers and community projects build on it." src="docs/images/schema-open-apis-en-light.png">
</picture>

## Who is it for?

| You are... | Start here |
|---|---|
| **An organisation** (company, municipality, grid operator, water company, shop, transport operator, housing association) | [Why an open API?](docs/en/why.md) · [Proposals per sector](docs/voorstellen/index.md) (Dutch) · [API guidelines](docs/en/guidelines.md) |
| **A citizen or user** who wants to ask an organisation for an API | [Citizen kit with request templates](docs/en/citizen-kit.md) · [Tracker of requests](docs/tracker.md) (Dutch) |
| **A developer** | [Examples: OpenAPI, mock server, Home Assistant](docs/voorbeelden.md) (Dutch text, code in English) · [Good examples in practice](docs/goede-voorbeelden.md) (Dutch) |
| **A policy maker or lawyer** | [Legal context (GDPR, Data Act, Open Data Directive)](docs/en/legal.md) |

## What's inside

- **[Why](docs/en/why.md)**: the business case in plain language: fewer customer service
  questions, more innovation, the energy transition, trust.
- **[Good examples](docs/goede-voorbeelden.md)** (Dutch): existing open APIs and datasets
  (Energy-Charts, KNMI, PDOK, RDW, NS, Tibber, ...) with their licence, key and limits.
- **[Proposals per sector](docs/voorstellen/index.md)** (Dutch): which data, which endpoints, what
  people can do with them and what to watch out for regarding privacy.
- **[API guidelines](docs/en/guidelines.md)**: OpenAPI 3.1, OAuth 2.0 with consent per customer,
  webhooks, rate limits, versioning, sandbox, open licences, local access to devices, security by
  design. Aligned with the Dutch NL API Design Rules.
- **[Legal context](docs/en/legal.md)**: GDPR Art. 20, the EU Data Act, the Open Data Directive
  and its Dutch implementation, and the Dutch Open Government Act (Woo). *Not legal advice.*
- **[Citizen kit](docs/en/citizen-kit.md)**: friendly, short request templates (Dutch and English)
  and tips.
- **[Tracker](docs/tracker.md)** (Dutch): which requests are open and what was the response?
- **[Examples](docs/voorbeelden.md)**: two OpenAPI 3.1 specifications, a mock server, a Home
  Assistant package, an example integration and a signed-webhook receiver. All tested in CI,
  including in a real Home Assistant.

## Examples

```bash
# Start the mock server (only Python 3.10 or newer, no extra packages)
python3 examples/mock-server/mock_server.py --port 8080

# Waste collection calendar (open data, no key)
curl "http://127.0.0.1:8080/waste/v1/collections?postalCode=1234AB&houseNumber=1"

# Today's dynamic prices (with the demo key)
curl -H "Authorization: Bearer demo-token" http://127.0.0.1:8080/energy/v1/prices
```

See [docs/voorbeelden.md](docs/voorbeelden.md) for the Home Assistant side and the tests.

## Contributing

Everyone can contribute: a proposal for an organisation, a response you received, an improvement
to the text or the examples. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Tone: positive, inviting and factual. Issues and pull
requests are welcome in English or Dutch.

New ideas and extensions are always welcome. Open an
[improvement issue](https://github.com/the-cyberspace/open-koppelingen/issues/new?template=verbetering.yml) and describe what you would like to see.

## Support this project

⭐ If this project is useful to you, please give it a star on GitHub. It helps other people find it,
and it keeps me motivated to keep improving it. Bug reports, ideas and pull requests are just as
welcome: open an issue or a discussion.

## Licence

- **Content** (texts, templates, images): [CC BY 4.0](LICENSE). You may reuse everything, also in
  your own letters and presentations, with attribution: *"open-koppelingen,
  <https://github.com/the-cyberspace/open-koppelingen>, CC BY 4.0"*.
- **Code and examples** (everything under `examples/` and `tests/`, plus the workflows):
  [MIT](LICENSE-CODE).

You may send the request templates without attribution; a link to this project is appreciated.

---

## Nederlands

**Open koppelingen** moedigt bedrijven en overheden aan om open, gedocumenteerde API's en open data
aan te bieden, zodat mensen en de open-sourcegemeenschap (zoals Home Assistant) er nuttige dingen
mee kunnen bouwen. De volledige Nederlandse tekst staat op de website:
<https://the-cyberspace.github.io/open-koppelingen/>, met voorstellen per sector, een
API-handreiking, de juridische context, een burgerkit met briefsjablonen en een tracker van
verzoeken. Meedoen kan in het Nederlands, zie [CONTRIBUTING.nl.md](CONTRIBUTING.nl.md).
