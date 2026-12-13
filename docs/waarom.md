# Waarom een open API?

Een API is een vaste, gedocumenteerde manier waarop computers gegevens uitwisselen. Een **open**
API is een API waarvan de documentatie openbaar is en waar iedereen (met toestemming waar dat
nodig is) op kan bouwen. Deze pagina legt uit wat dat een organisatie oplevert, in gewone taal.

## In het kort

| Wat het oplevert | Hoe |
|---|---|
| **Minder vragen bij de klantenservice** | Klanten zien zelf, op het moment dat het ertoe doet, wat ze willen weten: hun tarief, de ophaaldag, een storing. |
| **Minder onvoorspelbaar verkeer** | Zonder API gaan mensen websites en apps nabootsen ("scrapen"). Dat geeft piekbelasting en breekt bij elke wijziging. Een API met limieten is voorspelbaar. |
| **Innovatie zonder eigen ontwikkelkosten** | De community bouwt koppelingen, dashboards en slimme regels. Home Assistant noemt zelf meer dan 1600 integraties, grotendeels gemaakt en onderhouden door vrijwilligers. |
| **Energietransitie** | Verbruik verschuiven naar momenten met veel zon en wind lukt alleen als apparaten en mensen de prijs en het aanbod kennen. |
| **Vertrouwen en tevreden klanten** | Een organisatie die laat zien wat ze over je weet en je zelf laat kiezen met wie je het deelt, wint vertrouwen. |
| **Klaar voor wet- en regelgeving** | De AVG, de EU Data Act en de Open Data-richtlijn wijzen allemaal dezelfde kant op: gegevens gestructureerd en machineleesbaar beschikbaar maken. Zie [Juridische context](juridisch.md). |

## Wat er gebeurt als er geen API is

Mensen willen hun gegevens toch gebruiken. Dan ontstaan onofficiële koppelingen die de app of
website van een organisatie nabootsen. Dat is voor iedereen onhandig:

- **Voor klanten:** het werkt tot de organisatie iets aanpast, en dan werkt het bij iedereen
  tegelijk niet meer. Soms moeten ze hun wachtwoord in software van derden zetten.
- **Voor de organisatie:** onverwacht verkeer, geen zicht op wie wat doet, en supportvragen over
  iets wat je niet zelf hebt gebouwd.
- **Voor de community:** vrijwilligers besteden hun tijd aan het repareren van koppelingen in
  plaats van aan nuttige functies.

Een officiële API lost dat op: stabiel, met een eigen sleutel per klant die hij zelf kan intrekken,
en met documentatie waarop iedereen kan bouwen.

## Businesscase per sector

### Energieleveranciers

- **Wat klanten willen:** actuele tarieven en vaste kosten, dynamische prijzen, verbruik per uur of
  dag, het termijnbedrag.
- **Wat het oplevert:** minder vragen over de jaarafrekening, klanten die hun verbruik begrijpen
  en verschuiven, een sterke naam in de community (die adviseert actief welke leverancier
  "goed koppelt").
- **Bestaande voorbeelden:** onder meer [Tibber](goede-voorbeelden.md#tibber) biedt klanten een
  gedocumenteerde API; [Energy-Charts](goede-voorbeelden.md#energy-charts) laat zien hoe een
  open-data-API met limieten en een licentie eruitziet.

### Netbeheerders

- **Wat mensen willen:** storingen in de buurt, geplande onderhoudswerkzaamheden, (later) signalen
  over netcongestie.
- **Wat het oplevert:** minder telefoontjes bij een storing ("is het alleen bij mij?"), en
  huishoudens die meewerken aan het ontlasten van het net.
- **Bestaand begin:** Liander publiceert actuele storingsdata als open data onder CC BY 4.0 (zie
  [goede voorbeelden](goede-voorbeelden.md#liander-storingen)).

### Gemeenten en afvalinzamelaars

- **Wat inwoners willen:** de afvalkalender per adres, als JSON en als agenda (iCal), inclusief
  wijzigingen rond feestdagen.
- **Wat het oplevert:** minder verkeerd aangeboden containers, minder vragen bij het
  klantcontactcentrum, minder belasting van de website. Het past bij "open, tenzij" en de
  Open Data-richtlijn.

### Waterbedrijven en waterschappen

- **Wat mensen willen:** waterhardheid per postcode (om de vaatwasser goed in te stellen),
  storingen en onderbrekingen, waterstanden en meetgegevens.
- **Wat het oplevert:** minder vragen, beter afgestelde apparaten (minder zout en energie),
  betrokken inwoners.

### Supermarkten en winkels

- **Wat klanten willen:** hun boodschappenlijst lezen en aanvullen, productinformatie (voedingswaarden,
  allergenen), aanbiedingen, terugroepacties voor producten die ze kochten.
- **Wat het oplevert:** een lijst die vanzelf gevuld wordt (de koffie is bijna op), trouwere
  klanten, minder scraping. Mensen met een dieet of allergie worden echt geholpen.

### Vervoerders

- **Wat reizigers willen:** actuele vertrektijden, storingen, beschikbaarheid van deelfietsen.
- **Bestaand voorbeeld:** het [NS API-portaal](goede-voorbeelden.md#ns-api-portaal) en open
  OV-data via [NDOV Loket](https://ndovloket.nl/).

### Woningcorporaties

- **Wat huurders willen:** de status van een reparatieverzoek, geplande werkzaamheden, het
  energielabel en gegevens van collectieve installaties (warmtepomp, zonnepanelen op het dak).
- **Wat het oplevert:** minder "wanneer komt de monteur?"-telefoontjes, en huurders die hun
  energiegebruik afstemmen op de installatie.

### Fabrikanten van apparaten

- **Wat gebruikers willen:** lokale toegang tot hun eigen apparaat (zonder cloud), een
  gedocumenteerde API, en hun gegevens als het apparaat of de dienst stopt.
- **Wat het oplevert:** apparaten die blijven werken, positieve reviews in de community, en
  voorbereid zijn op de [EU Data Act](juridisch.md#eu-data-act). Goede voorbeelden zijn de
  [P1-poort van de slimme meter](goede-voorbeelden.md#p1-poort-slimme-meter) en apparaten met een
  [gedocumenteerde lokale API](goede-voorbeelden.md#homewizard-lokale-api).

## Veelgestelde vragen van organisaties

**Is dit niet duur?** Een eerste versie kan klein zijn: alleen lezen, een paar endpoints, een
persoonlijke sleutel. De [voorbeeld-specificaties](voorbeelden.md) laten zien hoe klein. Veel
organisaties hebben deze data al in een interne API voor hun eigen app.

**Wat als mensen er rare dingen mee doen?** Met een sleutel per gebruiker, rate limits en
duidelijke voorwaarden heb je meer controle dan nu, waar mensen je website nabootsen.

**Hoe zit het met privacy?** Persoonsgegevens deel je alleen met de klant zelf of met wie hij daar
toestemming voor geeft, en hij kan die toestemming intrekken. Zie de
[API-handreiking](handreiking.md#toestemming-en-privacy).

**Moeten we alles meteen open zetten?** Nee. Begin met wat het meest gevraagd wordt en het minst
gevoelig is, bijvoorbeeld de afvalkalender of tarieven. Breid uit op basis van feedback.

**Wie onderhoudt de koppeling in Home Assistant?** Vaak doet de community dat. Je kunt ook zelf
bijdragen: sommige organisaties onderhouden zelf een integratie in Home Assistant of werken samen
met de maker. Zie [developers.home-assistant.io](https://developers.home-assistant.io/).
