# Waterbedrijven en waterschappen

## Drinkwaterbedrijven

| Gegevens | Wat mensen ermee kunnen |
|---|---|
| Waterhardheid en -samenstelling per postcode | Vaatwasser, wasmachine en ontharder goed instellen: minder zout, zeep en energie |
| Storingen en geplande onderbrekingen per gebied | Een melding vooraf, en bij een storing weten dat het niet aan je eigen leiding ligt |
| Meterstanden en verbruik (bij slimme watermeters, met toestemming) | Lekkage vroeg ontdekken, verbruik vergelijken |

Voorbeeld-endpoints:

```text
GET /water-quality?postal_code=1234AB      hardheid (°dH en mmol/l), meetdatum
GET /outages?postal_code_area=1234         storingen en onderbrekingen
```

Waterkwaliteit per gebied en storingen zijn geen persoonsgegevens; publiceer ze als open data.

## Waterschappen

| Gegevens | Wat mensen ermee kunnen |
|---|---|
| Waterstanden en neerslag van eigen meetpunten | Een melding bij hoog water in de beek of polder |
| Peilbesluiten en gemaalstatus | Begrijpen waarom het water stijgt of daalt |
| Zwemwaterkwaliteit en blauwalg | Weten of je veilig kunt zwemmen |

Veel waterschappen tonen deze meetgegevens al op een portaal. Een gedocumenteerde API met een open
licentie maakt ze ook bruikbaar voor apps en Home Assistant. Rijkswaterstaat doet dit al voor de
grote rivieren via de [Waterwebservices](https://rijkswaterstaatdata.nl/waterdata/).
