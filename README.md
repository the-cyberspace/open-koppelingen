# Open koppelingen

**Open API's voor een slim en open thuis.** *Open APIs for the open smart home.*

[![CI](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/ci.yml/badge.svg)](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/ci.yml)
[![Website](https://github.com/the-cyberspace/open-koppelingen/actions/workflows/pages.yml/badge.svg)](https://the-cyberspace.github.io/open-koppelingen/)
[![Inhoud: CC BY 4.0](https://img.shields.io/badge/inhoud-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)

Steeds meer mensen gebruiken thuis software als [Home Assistant](https://www.home-assistant.io/) om
energie te besparen, de afvalkalender niet te vergeten of te zien wanneer stroom goedkoop en groen
is. Dat werkt het best als organisaties hun gegevens aanbieden via een **open, gedocumenteerde
koppeling (API)**. Dit project helpt daarbij: met voorstellen per sector, een handreiking voor een
goede API, de juridische achtergrond, briefsjablonen en werkende voorbeelden.

**Website:** <https://the-cyberspace.github.io/open-koppelingen/>

## Zo ziet dat eruit

![Home Assistant-dashboard met de actuele stroomprijs, het goedkoopste kwartier, verbruik en teruglevering van gisteren, en de afvalkalender met de volgende ophaaldag. Alle data is fictief.](docs/images/voorbeeld-dashboard.png)

*Een echte Home Assistant (2026.12) met data uit de voorbeeld-API's van dit project. Alle data is
fictief.* Links: wat een energieleverancier kan aanbieden (actuele prijs, goedkoopste kwartier,
tarief, verbruik). Rechts: een afvalkalender als open data, met een herinnering de avond van
tevoren. Precies dit voorbeeld kun je zelf draaien, zie [Voorbeelden](#voorbeelden).

![Schema: een organisatie biedt een gedocumenteerde open API aan, met toestemming van de klant, webhooks en een open licentie; Home Assistant, apps, onderzoekers en buurtinitiatieven bouwen erop.](docs/images/schema-open-koppelingen.png)

## Voor wie?

| Je bent... | Begin hier |
|---|---|
| **Organisatie** (bedrijf, gemeente, netbeheerder, waterbedrijf, winkel, vervoerder, corporatie) | [Waarom een open API?](docs/waarom.md) · [Voorstellen per sector](docs/voorstellen/index.md) · [API-handreiking](docs/handreiking.md) |
| **Burger of gebruiker** die een organisatie wil vragen om een koppeling | [Burgerkit met briefsjablonen](docs/burgerkit/index.md) · [Tracker van verzoeken](docs/tracker.md) |
| **Ontwikkelaar** | [Voorbeelden: OpenAPI, mock-server, Home Assistant](docs/voorbeelden.md) · [Goede voorbeelden uit de praktijk](docs/goede-voorbeelden.md) |
| **Beleidsmaker of jurist** | [Juridische context (AVG, Data Act, Open Data-richtlijn)](docs/juridisch.md) |

## Wat staat erin?

- **[Waarom](docs/waarom.md)**: de businesscase in gewone taal: minder klantenservice, meer
  innovatie, energietransitie, vertrouwen.
- **[Goede voorbeelden](docs/goede-voorbeelden.md)**: bestaande open API's en datasets
  (Energy-Charts, KNMI, PDOK, RDW, NS, Tibber, ...) met licentie, sleutel en limieten.
- **[Voorstellen per sector](docs/voorstellen/index.md)**: welke data, welke endpoints, wat
  mensen ermee kunnen en waar je op moet letten voor privacy.
- **[API-handreiking](docs/handreiking.md)**: OpenAPI 3.1, OAuth 2.0 met toestemming per klant,
  webhooks, rate limits, versiebeheer, sandbox, open licenties, lokale toegang tot apparaten,
  security by design. Sluit aan op de NL API Design Rules.
- **[Juridische context](docs/juridisch.md)**: AVG art. 20, de EU Data Act, de Open
  Data-richtlijn / Wet hergebruik van overheidsinformatie en de Woo. *Geen juridisch advies.*
- **[Burgerkit](docs/burgerkit/index.md)**: vriendelijke, korte briefsjablonen (NL en EN) en tips.
- **[Tracker](docs/tracker.md)**: welke verzoeken lopen er en wat was de reactie?
- **[Voorbeelden](docs/voorbeelden.md)**: twee OpenAPI 3.1-specificaties, een mock-server, een
  Home Assistant-package, een voorbeeld-integratie en een webhook-ontvanger. Alles getest in CI,
  ook in een echte Home Assistant.

## Voorbeelden

```bash
# Mock-server starten (alleen Python 3.10 of nieuwer nodig, geen extra pakketten)
python3 examples/mock-server/mock_server.py --port 8080

# Afvalkalender (open data, geen sleutel)
curl "http://127.0.0.1:8080/waste/v1/collections?postalCode=1234AB&houseNumber=1"

# Dynamische prijzen van vandaag (met de demo-sleutel)
curl -H "Authorization: Bearer demo-token" http://127.0.0.1:8080/energy/v1/prices
```

Zie [docs/voorbeelden.md](docs/voorbeelden.md) voor de Home Assistant-kant en de tests.

## Meedoen

Iedereen kan bijdragen: een voorstel voor een organisatie, een reactie die je kreeg, een
verbetering van de tekst of de voorbeelden. Lees [CONTRIBUTING.md](CONTRIBUTING.md) en de
[gedragscode](CODE_OF_CONDUCT.md). Toon: positief, uitnodigend en feitelijk.

## Licentie

- **Inhoud** (teksten, sjablonen, afbeeldingen): [CC BY 4.0](LICENSE). Je mag alles hergebruiken,
  ook in je eigen brieven en presentaties, met bronvermelding: *"open-koppelingen,
  <https://github.com/the-cyberspace/open-koppelingen>, CC BY 4.0"*.
- **Code en voorbeelden** (alles onder `examples/` en `tests/`, plus de workflows):
  [MIT](LICENSE-CODE).

Briefsjablonen mag je zonder bronvermelding versturen; een link naar dit project wordt wel
gewaardeerd.

---

## English summary

**Open koppelingen** ("open connections") encourages companies and public bodies to offer open,
documented APIs and open data, so that people and the open-source community (Home Assistant and
others) can build useful things. It contains:

- the [business case](docs/en/why.md) for organisations;
- [API guidelines](docs/en/guidelines.md) (OpenAPI 3.1, OAuth 2.0 consent, webhooks, versioning,
  open licences, local device access), aligned with the Dutch NL API Design Rules;
- the [legal context](docs/en/legal.md) (GDPR Art. 20, EU Data Act, Open Data Directive), *not legal
  advice*;
- a [citizen kit](docs/en/citizen-kit.md) with friendly request templates;
- tested [examples](docs/voorbeelden.md): two OpenAPI 3.1 specs, a mock server, a Home Assistant
  package, an example integration and a signed-webhook receiver.

Most pages are in Dutch because the first audience is the Netherlands; the core pages are also
available [in English](docs/en/index.md). Content is CC BY 4.0, code is MIT.
