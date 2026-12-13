# Voorbeelden

Werkende voorbeelden om te laten zien hoe klein en concreet een open API kan zijn. Alles staat in
de map [`examples/`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples) en wordt bij elke wijziging automatisch getest, ook in een
echte Home Assistant. **Alle data is verzonnen.**

![Home Assistant-dashboard met sensoren uit de voorbeeld-API's: stroomprijs nu, goedkoopste kwartier, leveringstarief, termijnbedrag, verbruik en teruglevering van gisteren, en de afvalkalender met de komende ophaaldagen. Alle data is fictief.](images/voorbeeld-dashboard-light.png#only-light)
![Home Assistant-dashboard met sensoren uit de voorbeeld-API's: stroomprijs nu, goedkoopste kwartier, leveringstarief, termijnbedrag, verbruik en teruglevering van gisteren, en de afvalkalender met de komende ophaaldagen. Alle data is fictief.](images/voorbeeld-dashboard-dark.png#only-dark)

| Onderdeel | Bestand |
|---|---|
| OpenAPI 3.1: energie (verbruik, tarieven, prijzen, webhooks) | [`examples/openapi/energie-verbruik-tarieven.openapi.yaml`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/openapi/energie-verbruik-tarieven.openapi.yaml) |
| OpenAPI 3.1: afvalkalender (open data, JSON en iCal) | [`examples/openapi/afvalkalender.openapi.yaml`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/openapi/afvalkalender.openapi.yaml) |
| Mock-server (alleen Python-standaardbibliotheek) | [`examples/mock-server/mock_server.py`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/mock-server/mock_server.py) |
| Home Assistant-package (REST, templates, automatiseringen, webhook) | [`examples/home-assistant/packages/`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/home-assistant/packages/open_koppelingen_voorbeeld.yaml) |
| Voorbeeld-integratie voor Home Assistant (config flow, coördinator, sensoren) | [`examples/home-assistant/custom_components/`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/home-assistant/custom_components/open_koppelingen_voorbeeld) |
| Webhook-ontvanger met controle van de handtekening | [`examples/webhook/ontvanger.py`](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/webhook/ontvanger.py) |
| Tests | [`tests/`](https://github.com/the-cyberspace/open-koppelingen/blob/main/tests) |

## Mock-server

De mock-server serveert beide API's met nepdata, precies volgens de specificaties. Je hebt alleen
Python 3.10 of nieuwer nodig (op Windows ook `pip install tzdata`).

```bash
git clone https://github.com/the-cyberspace/open-koppelingen.git
cd open-koppelingen
python3 examples/mock-server/mock_server.py --port 8080
```

Standaard luistert hij alleen op je eigen computer (`127.0.0.1`). Draait Home Assistant op een
ander apparaat, start dan met `--host 0.0.0.0` en gebruik het IP-adres van je computer. Het is
een demo: zet hem niet open op internet.

| Omgevingsvariabele | Standaard | Betekenis |
|---|---|---|
| `MOCK_TOKEN` | `demo-token` | Sleutel voor de energie-API |
| `MOCK_RATE_LIMIT` | `120` | Verzoeken per minuut per client (daarboven: HTTP 429) |

## Energie: verbruik en tarieven

Een klant-API van een (fictieve) energieleverancier. Toegang met toestemming van de klant: OAuth 2.0
met PKCE of een persoonlijke sleutel (in de mock: `demo-token`).

```bash
T="Authorization: Bearer demo-token"
curl -H "$T" http://127.0.0.1:8080/energy/v1/contract
curl -H "$T" "http://127.0.0.1:8080/energy/v1/tariffs?date=2026-12-13"
curl -H "$T" "http://127.0.0.1:8080/energy/v1/prices?date=2026-12-13"
curl -H "$T" "http://127.0.0.1:8080/energy/v1/usage?from=2026-12-01&to=2026-12-07&resolution=day"
curl http://127.0.0.1:8080/energy/v1/openapi.json      # de specificatie, zonder sleutel
```

Een stukje van de response van `/prices` (kwartierprijzen, tijden met tijdzone):

```json
{
  "date": "2026-12-13",
  "commodity": "electricity",
  "unit": "EUR/kWh",
  "interval_minutes": 15,
  "vat_included": true,
  "prices": [
    { "start": "2026-12-13T00:00:00+01:00", "end": "2026-12-13T00:15:00+01:00", "price": 0.23623 }
  ]
}
```

Fouten volgen RFC 9457:

```json
{ "type": "about:blank", "title": "Niet geautoriseerd", "status": 401,
  "detail": "Geef een geldige sleutel mee: Authorization: Bearer <token>", "instance": "/energy/v1/contract" }
```

## Afvalkalender

Open data zonder sleutel, als JSON en als agenda (iCal):

```bash
curl "http://127.0.0.1:8080/waste/v1/collections?postalCode=1234AB&houseNumber=1"
curl "http://127.0.0.1:8080/waste/v1/collection-calendar?postalCode=1234AB&houseNumber=1"
curl http://127.0.0.1:8080/waste/v1/waste-types
```

De agenda-URL kun je in elke agenda-app als abonnement toevoegen, of in Home Assistant met de
integratie [Remote Calendar](https://www.home-assistant.io/integrations/remote_calendar/).

## Home Assistant

### Package (YAML)

Het [package](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/home-assistant/packages/open_koppelingen_voorbeeld.yaml) laat zien wat je
met alleen standaardonderdelen van Home Assistant kunt:

- [REST-sensoren](https://www.home-assistant.io/integrations/rest/) voor prijzen, tarief, verbruik
  van gisteren en de afvalkalender;
- [template-sensoren](https://www.home-assistant.io/integrations/template/) voor de prijs van dit
  kwartier, het goedkoopste kwartier en "wat moet er morgen aan de weg";
- een automatisering die om 19:00 een herinnering geeft als er de volgende dag wordt opgehaald;
- een automatisering met een [webhooktrigger](https://www.home-assistant.io/integrations/webhook/)
  die de prijzen direct ophaalt als de API meldt dat er nieuwe zijn.

Zo gebruik je het:

1. Kopieer het bestand naar `<config>/packages/` en laad packages in `configuration.yaml`:

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

2. Vervang `MOCK_HOST` door het adres van de mock-server, bijvoorbeeld `192.0.2.10:8080`.
3. Zet in `secrets.yaml`: `open_koppelingen_token: "Bearer demo-token"`.
4. Herstart Home Assistant.

### Voorbeeld-integratie

De [voorbeeld-integratie](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/home-assistant/custom_components/open_koppelingen_voorbeeld)
laat zien hoe een echte integratie eruitziet als een organisatie een nette API heeft. Het is een
**leervoorbeeld**, geen product. Ze volgt de basisregels voor integraties:

- instellen via de gebruikersinterface (config flow), met controle van de sleutel;
- één [DataUpdateCoordinator](https://developers.home-assistant.io/docs/integration_fetching_data/)
  die alle data in één ronde ophaalt;
- een losse API-client (`api.py`), zodat die apart te testen en te publiceren is;
- vertalingen in het Nederlands en Engels;
- bij een ingetrokken sleutel vraagt Home Assistant de gebruiker om opnieuw in te loggen.

Kopieer de map naar `<config>/custom_components/`, herstart, en voeg de integratie toe via
*Instellingen → Apparaten & diensten → Integratie toevoegen*.

## Webhooks

De energie-API kan berichten sturen als er nieuwe prijzen of tarieven zijn. Berichten zijn
ondertekend volgens [Standard Webhooks](https://www.standardwebhooks.com/). De
[voorbeeld-ontvanger](https://github.com/the-cyberspace/open-koppelingen/blob/main/examples/webhook/ontvanger.py) controleert de handtekening en de tijd,
negeert dubbele berichten en stuurt geldige berichten desgewenst door naar Home Assistant:

```bash
# 1. abonnement aanmaken; bewaar het 'secret' uit de response
curl -H "Authorization: Bearer demo-token" -H "Content-Type: application/json" \
  -d '{"url": "http://127.0.0.1:8090/", "events": ["prices.published"]}' \
  http://127.0.0.1:8080/energy/v1/webhooks

# 2. ontvanger starten (stuurt door naar de webhook-automatisering in Home Assistant)
WEBHOOK_SECRET=whsec_... \
HA_WEBHOOK_URL=http://homeassistant.local:8123/api/webhook/open-koppelingen-demo \
python3 examples/webhook/ontvanger.py --port 8090

# 3. in de mock een event laten afgaan (alleen voor demo's)
curl -X POST http://127.0.0.1:8080/_mock/events/prices.published
```

## Zo is het getest

Bij elke wijziging draait [GitHub Actions](https://github.com/the-cyberspace/open-koppelingen/blob/main/.github/workflows/ci.yml):

- **OpenAPI-validatie** met `openapi-spec-validator`, [Spectral](https://github.com/stoplightio/spectral)
  en de [ADR-checker](https://developer.overheid.nl/kennisbank/api-ontwikkeling/tools/api-design-rules-linter)
  van de overheid (NL API Design Rules);
- **pytest**: elk endpoint van de mock-server, met validatie van elke response tegen het schema
  uit de specificatie, de overgang naar en van zomertijd (92 en 100 kwartieren), foutmeldingen,
  rate limiting, iCal en webhooks met handtekeningen;
- **Home Assistant-rooktest**: een echte Home Assistant start met het package en de
  voorbeeld-integratie, doorloopt de config flow (ook met een foute sleutel), controleert alle
  sensoren en laat de webhook-automatisering afgaan;
- **hassfest** voor de voorbeeld-integratie;
- **markdownlint** en een **linkcheck** voor de documentatie.

Zelf draaien:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```
