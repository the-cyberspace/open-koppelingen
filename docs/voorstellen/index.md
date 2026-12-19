# Voorstellen per sector

Hieronder staat per soort organisatie welke gegevens mensen het meest zouden helpen, hoe een eerste
API eruit kan zien, wat je ermee kunt bouwen en waar je op moet letten voor privacy. Het zijn
**voorstellen**: een startpunt voor een gesprek, geen eisenpakket.

| Sector | Kern van het voorstel | Soort data |
|---|---|---|
| [Energieleveranciers](energie.md#energieleveranciers) | Tarieven, dynamische prijzen, verbruik, termijnbedrag | Persoonlijk (met toestemming) |
| [Netbeheerders](energie.md#netbeheerders) | Storingen, onderhoud, netcongestie | Open data |
| [Gemeenten en afvalinzamelaars](gemeenten.md) | Afvalkalender, meldingen openbare ruimte, bekendmakingen | Open data |
| [Waterbedrijven en waterschappen](water.md) | Waterhardheid, storingen, meetgegevens, beregeningsverboden | Open data |
| [Supermarkten en winkels](retail.md) | Boodschappenlijst, productinformatie, terugroepacties | Persoonlijk + open |
| [Vervoerders](vervoer.md) | Vertrektijden, storingen, deelfietsen, brandstofprijzen | Open data |
| [Woningcorporaties](wonen.md) | Reparatieverzoeken, werkzaamheden, installaties | Persoonlijk (met toestemming) |
| [Fabrikanten van apparaten](apparaten.md) | Lokale API, hubs en bruggen, open NFC-tags voor filament, Data Act | Apparaatdata |

## Drie soorten koppelingen

1. **Open data** (geen persoonsgegevens): iedereen mag het gebruiken, zonder of met een simpele
   sleutel. Voorbeeld: de afvalkalender per postcode, storingen per gebied. Gebruik een open
   licentie (CC0 of CC BY 4.0).
2. **Persoonlijke data met toestemming**: de klant geeft zelf toegang, bij voorkeur via OAuth 2.0
   of een persoonlijke sleutel, en kan die altijd intrekken. Voorbeeld: verbruik, contract,
   boodschappenlijst.
3. **Lokale toegang tot apparaten**: het apparaat in huis is via het eigen netwerk te bereiken met
   een gedocumenteerde API, zonder cloud. Voorbeeld: de P1-poort, een thuisbatterij, een laadpaal.

Hoe je dat technisch netjes doet, staat in de [API-handreiking](../handreiking.md). Een volledig
uitgewerkt voorbeeld voor energie en afval staat bij de [voorbeelden](../voorbeelden.md).

## Hoe gebruik je deze voorstellen?

- **Als organisatie:** kies één klein, veelgevraagd onderdeel en begin daar. Vraag de community om
  feedback op een conceptspecificatie; [open gerust een issue](https://github.com/the-cyberspace/open-koppelingen/issues/new/choose).
- **Als burger:** verwijs in je brief naar de pagina van de sector. Gebruik de
  [burgerkit](../burgerkit/index.md) voor de brief zelf.
