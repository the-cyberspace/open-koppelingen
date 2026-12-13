# Vervoer en mobiliteit

## Openbaar vervoer en deelvervoer

Er is al veel open data: het [NS API-portaal](../goede-voorbeelden.md#ns-api-portaal),
[NDOV Loket](https://ndovloket.nl/) en [OVapi](https://www.ovapi.nl/). Voorstellen om dat verder
te verbeteren:

| Gegevens | Wat mensen ermee kunnen |
|---|---|
| Beschikbaarheid van deelfietsen en -scooters per station | "Er staan nog 3 fietsen" op het dashboard bij de voordeur |
| Liften en roltrappen buiten gebruik | Reizigers met een beperking plannen beter |
| Drukte per trein | Een rustiger trein kiezen |

## Brandstof- en laadprijzen

Er is in Nederland geen officiële open bron met actuele prijzen per tankstation. De ACM schreef op
[5 november 2026](https://www.acm.nl/en/node/29818) dat het verplicht delen van
brandstofprijsdata de transparantie vergroot, en adviseert dat een centrale, onafhankelijke
organisatie die prijzen verzamelt, zoals in Duitsland. Tot die er is, kunnen tankstationketens en
laadpaalaanbieders hun prijzen zelf als open data publiceren:

```text
GET /stations?lat=52.09&lon=5.12&radius_km=10     stations in de buurt
GET /stations/{id}/prices                         actuele prijzen per product
```

Voor laadpalen helpen ook de actuele status (vrij/bezet) en het tarief per kWh.

## Privacy

Locatie- en reisgegevens van personen zijn gevoelig. Bovenstaande voorstellen gaan over gegevens
van stations en voertuigen in het algemeen, niet over individuele reizigers.
