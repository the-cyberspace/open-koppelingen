# Energie: leveranciers en netbeheerders

## Energieleveranciers

### Welke data

| Gegevens | Waarom |
|---|---|
| Contracttarieven per component (levering, teruglevering, vaste kosten), inclusief btw | Kosten in Home Assistant kloppen meteen, ook na een tariefwijziging |
| Dynamische prijzen per interval (kwartier of uur), voor vandaag en morgen | Wasmachine, auto en batterij plannen op goedkope en groene momenten |
| Verbruik en teruglevering per uur en dag, zoals al in de klantomgeving staat | Eén plek voor alle energiedata, zonder handmatig overtypen |
| Termijnbedrag, contractperiode, verwachte eindafrekening | Geen verrassingen bij de jaarafrekening |

### Voorbeeld-endpoints

Uitgewerkt in de [voorbeeld-specificatie](../voorbeelden.md#energie-verbruik-en-tarieven):

```text
GET  /contract                       contract en termijnbedrag
GET  /tariffs?date=2026-12-13        tarieven per component
GET  /prices?date=2026-12-13         dynamische prijzen per interval
GET  /usage?from=...&to=...&resolution=hour|day
POST /webhooks                       push bij nieuwe tarieven of prijzen
```

### Wat mensen ermee kunnen

- De actuele kosten per apparaat zien in het [energiedashboard](https://www.home-assistant.io/integrations/energy/).
- Automatisch laden of wassen in de goedkoopste uren.
- Een melding als het termijnbedrag te laag lijkt ten opzichte van het verbruik.
- Buiten Home Assistant: energiecoaches en vergelijkers die met toestemming meekijken.

### Privacy

Verbruiksdata per uur zegt iets over iemands leefpatroon. Daarom: alleen met toestemming van de
klant, per scope (bijvoorbeeld "tarieven" los van "verbruik"), intrekbaar in de klantomgeving, en
met een overzicht van wie er toegang heeft.

## Netbeheerders

### Welke data

| Gegevens | Waarom |
|---|---|
| Actuele storingen per postcodegebied, met oorzaak en verwachte hersteltijd | "Is het alleen bij mij of in de hele buurt?" |
| Gepland onderhoud | Vooraf weten wanneer de stroom even uit gaat |
| Signalen over netcongestie (later) | Huishoudens kunnen verbruik verschuiven om het net te ontlasten |

### Voorbeeld-endpoints

```text
GET /outages?postal_code_area=1234          actuele storingen in een gebied
GET /planned-maintenance?postal_code_area=1234
GET /outages.geojson                        alle storingen als kaartlaag
```

### Wat mensen ermee kunnen

- Bij uitval direct zien of het een storing in de buurt is of iets in huis (aardlek, groep).
- Gevoelige apparatuur (vriezer, aquarium, servers) bewaken en de buren waarschuwen.

### Privacy

Storingen per postcodegebied (4 cijfers) zijn geen persoonsgegevens. Gebruik een open licentie.

### Goed begin

Liander publiceert storingen al als open data onder CC BY 4.0 (zie
[goede voorbeelden](../goede-voorbeelden.md#liander-storingen)). Documentatie, versiebeheer en
dezelfde opzet bij alle netbeheerders zouden de volgende stap zijn.
