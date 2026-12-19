# Gemeenten en afvalinzamelaars

## Afvalkalender

### Welke data

- Ophaaldagen per adres (postcode + huisnummer), per afvalsoort.
- Wijzigingen rond feestdagen, met een korte toelichting.
- Locaties van ondergrondse containers en milieustraten, met openingstijden.

### Voorbeeld-endpoints

Uitgewerkt in de [voorbeeld-specificatie](../voorbeelden.md#afvalkalender):

```text
GET /waste-types                                         alle afvalsoorten
GET /collections?postal_code=1234AB&house_number=1       ophaaldagen (JSON)
GET /collections.ics?postal_code=1234AB&house_number=1   dezelfde dagen als agenda (iCal)
```

Een **iCal-feed** (RFC 5545) is een makkelijke eerste stap: elke agenda-app en Home Assistant
([Remote Calendar](https://www.home-assistant.io/integrations/remote_calendar/)) kan zich erop
abonneren.

### Wat mensen ermee kunnen

- De avond van tevoren een herinnering: "Morgen GFT aan de weg."
- Een lampje bij de voordeur dat de kleur van de container aangeeft.
- Minder verkeerd aangeboden containers, dus minder zwerfafval en minder vragen.

### Privacy

Een postcode met huisnummer is een zoekvraag, geen persoonsgegeven in de data. Sla zoekvragen niet
op. Publiceer onder een open licentie (CC0 of CC BY 4.0).

### Achtergrond

Het past bij de [Open Data-richtlijn en de Wet hergebruik van overheidsinformatie](../juridisch.md#open-data-richtlijn-en-wet-hergebruik-van-overheidsinformatie)
en bij de [NL API Design Rules](../handreiking.md#nl-api-design-rules). Werkt een gemeente met een
inzamelaar of een softwareleverancier? Dan kan de gemeente dit in het contract of de aanbesteding
vragen.

## Andere gemeentelijke data

| Gegevens | Wat mensen ermee kunnen |
|---|---|
| Meldingen openbare ruimte (status van je eigen melding) | Een melding als de losse stoeptegel is gerepareerd |
| Bekendmakingen en vergunningen in de buurt | Op de hoogte blijven van plannen in je straat (al deels via [officielebekendmakingen.nl](https://zoek.officielebekendmakingen.nl/)) |
| Werkzaamheden en afsluitingen | Een andere route plannen |
| Parkeervergunning en bezoekersparkeren | Bezoek aanmelden vanuit een dashboard |

Voor meldingen openbare ruimte bestaat al open-sourcesoftware met een API:
[Signalen](https://signalen.org/), ontwikkeld door Amsterdam en gebruikt door meerdere
gemeenten. Een gemeente die zo'n systeem gebruikt, kan de status van meldingen en een
overzicht per buurt (zonder persoonsgegevens) relatief eenvoudig openstellen.

Bij persoonlijke data (eigen meldingen, parkeren) gelden dezelfde regels als bij bedrijven:
toestemming, intrekbaar, alleen het nodige.
