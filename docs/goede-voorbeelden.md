# Goede voorbeelden uit de praktijk

Deze organisaties bieden al open API's of open data aan. Ze laten zien dat het kan, en hoe. Per
bron staan toegang, licentie en (waar gedocumenteerd) limieten. Alles is nagekeken op de eigen
site van de bron op **13 december 2026**; voorwaarden kunnen veranderen, dus kijk bij gebruik
altijd zelf even na.

!!! tip "Iets toevoegen of klopt er iets niet meer?"
    [Open een issue](https://github.com/the-cyberspace/open-koppelingen/issues/new/choose) met een
    link naar de bron. We nemen alleen op wat op de eigen site van de organisatie te controleren is.

## Overzicht

| Bron | Wat | Toegang | Licentie | Home Assistant |
|---|---|---|---|---|
| [Energy-Charts](#energy-charts) | Elektriciteitsprijzen, opwek, "groen signaal" | Geen sleutel | CC BY 4.0 | Via REST of eigen integraties |
| [ENTSO-E](#entso-e-transparency-platform) | Europese marktdata (day-ahead-prijzen) | Gratis account + token | Zie voorwaarden ENTSO-E | Community-integraties |
| [Tibber](#tibber) | Prijzen en verbruik van de eigen klant | Persoonlijke sleutel | Klantdata | [Core-integratie](https://www.home-assistant.io/integrations/tibber/) |
| [KNMI Data Platform](#knmi-data-platform) | Weer- en klimaatdata | Anonieme of persoonlijke sleutel | Meestal CC BY 4.0 | Community-integraties |
| [PDOK](#pdok) | Adressen, kaarten, gebouwen | Geen sleutel | Per dataset | Via REST |
| [RDW Open Data](#rdw-open-data) | Voertuiggegevens, terugroepacties | Geen sleutel | Publiek domein (per dataset) | [Core-integratie](https://www.home-assistant.io/integrations/rdw/) |
| [Luchtmeetnet](#luchtmeetnet) | Luchtkwaliteit | Geen sleutel | Zie documentatie | Community-integraties |
| [NS API-portaal](#ns-api-portaal) | Reisinformatie | Gratis account + abonnement | Zie voorwaarden NS | [Core-integratie](https://www.home-assistant.io/integrations/nederlandse_spoorwegen/) |
| [P1-poort slimme meter](#p1-poort-slimme-meter) | Actueel verbruik, lokaal | Fysieke poort | Open standaard | [Core-integratie](https://www.home-assistant.io/integrations/dsmr/) |
| [HomeWizard](#homewizard-lokale-api) | Energiemeters, lokaal | Lokaal netwerk | Gedocumenteerde API | [Core-integratie](https://www.home-assistant.io/integrations/homewizard/) |
| [EU Safety Gate](#eu-safety-gate) | Waarschuwingen gevaarlijke producten | Geen sleutel | CC0 | Nog geen |
| [PVGIS](#pvgis) | Verwachte opbrengst zonnepanelen | Geen sleutel | Zie [juridische mededeling EC](https://commission.europa.eu/legal-notice_en) | Nog geen in core |
| [Open Food Facts](#open-food-facts) | Productinformatie, voedingswaarden | Geen sleutel | ODbL | Community-integraties |
| [Rijksmuseum](#rijksmuseum) | Collectie en afbeeldingen | Geen sleutel | Grotendeels CC0 | Via REST |
| [Liander storingen](#liander-storingen) | Actuele stroomstoringen | Geen sleutel | CC BY 4.0 | Nog geen |
| [CBS](#cbs-open-data) | Statistiek, o.a. adviesprijzen brandstof | Geen sleutel | CC BY 4.0 | Via REST |

## Energie

### Energy-Charts

[Energy-Charts](https://www.energy-charts.info/) (Fraunhofer ISE) heeft een
[openbare API](https://api.energy-charts.info/) met onder meer day-ahead-prijzen, opwek per bron
en een "signaal" voor groene stroom. De documentatie is een voorbeeld van hoe het moet:

- de **licentie** staat erbij: CC BY 4.0, met bronvermelding van Energy-Charts.info;
- **limieten** per IP en per endpoint zijn beschreven; bij overschrijding komt HTTP 429 met een
  `Retry-After`-header;
- het **uitfaseren** van endpoints wordt minstens zes maanden vooraf aangekondigd met de vlag
  `deprecated`;
- versie 2 heeft een machineleesbare catalogus van alle endpoints en een uniforme, zelfbeschrijvende
  response (tijdzone, eenheid, resolutie).

### ENTSO-E Transparency Platform

Het [Transparency Platform](https://transparency.entsoe.eu/) van de Europese netbeheerders
publiceert marktdata, waaronder day-ahead-prijzen per biedzone. Voor de RESTful API maak je een
gratis account aan en vraag je toegang aan; daarna maak je zelf een token aan. De stappen staan in
het [helpcentrum van ENTSO-E](https://transparencyplatform.zendesk.com/hc/en-us/articles/12845911031188).

### Tibber

Tibber biedt klanten een [developer-API](https://developer.tibber.com/) (GraphQL) waarmee ze hun
eigen prijzen en verbruik opvragen met een persoonlijke sleutel. Zonder sleutel geeft de API netjes
een foutmelding (`UNAUTHENTICATED`). Home Assistant heeft er een
[core-integratie](https://www.home-assistant.io/integrations/tibber/) voor.

### P1-poort slimme meter

De Nederlandse slimme meter heeft een **P1-poort**: een lokale, gestandaardiseerde poort waarop je
zelf een kastje of kabel aansluit om het actuele verbruik uit te lezen, zonder tussenkomst van een
bedrijf of cloud. De specificatie (DSMR P1 Companion Standard) wordt gepubliceerd door
[Netbeheer Nederland](https://www.netbeheernederland.nl/sites/default/files/2024-02/dsmr_5.0.2_p1_companion_standard.pdf).
Home Assistant leest dit met de [DSMR-integratie](https://www.home-assistant.io/integrations/dsmr/).
Een mooi voorbeeld van "lokaal en open" voor apparaten.

### HomeWizard (lokale API)

HomeWizard documenteert de [lokale API](https://api-documentation.homewizard.com/) van zijn
energiemeters openbaar. Daardoor werkt de
[Home Assistant-integratie](https://www.home-assistant.io/integrations/homewizard/) via het eigen
netwerk, zonder cloud.

### Liander storingen

Netbeheerder Liander publiceert actuele storingen en onderhoud per postcodegebied als open data
onder **CC BY 4.0** ([data.overheid.nl](https://data.overheid.nl/en/dataset/storingsdata-liander-actuele-storingen),
[Liander open data](https://www.liander.nl/over-ons/open-data)). De data komt uit een ArcGIS-service.
Een volgende stap zou documentatie en een stabiele, versiebeheerde API zijn; zie
[voorstellen voor netbeheerders](voorstellen/energie.md#netbeheerders).

### PVGIS

[PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/getting-started-pvgis/api-non-interactive-service_en)
van het Joint Research Centre van de Europese Commissie berekent de verwachte opbrengst van
zonnepanelen voor een locatie, helling en richting. Geen sleutel nodig. De documentatie noemt een
limiet van 30 verzoeken per seconde per IP-adres, met HTTP 429 als je daarboven komt. Voor
hergebruik gelden het [databeleid van het JRC](https://joint-research-centre.ec.europa.eu/about-us/service-standards-and-principles/data-policy_en)
en de [juridische mededeling van de Commissie](https://commission.europa.eu/legal-notice_en).

## Weer, klimaat en leefomgeving

### KNMI Data Platform

Het [KNMI Data Platform](https://developer.dataplatform.knmi.nl/) biedt onder meer een Open Data
API, een EDR API, WMS en een notificatiedienst. De [fair-use-regels](https://developer.dataplatform.knmi.nl/fair-use)
zijn helder:

- er is een **anonieme sleutel** voor publieke clients (gedeelde limieten, verloopt jaarlijks) en
  een **persoonlijke sleutel** na registratie;
- de meeste datasets vallen onder **CC BY 4.0**, met bronvermelding van het KNMI;
- bij te veel verzoeken komt HTTP 429; clients moeten dan steeds langer wachten (exponential backoff).

### PDOK

[PDOK](https://www.pdok.nl/) is het platform van de overheid voor geodata: adressen (BAG),
kaarten, luchtfoto's en meer. De [Locatieserver](https://api.pdok.nl/) zoekt adressen zonder
sleutel. De licentie staat per dataset vermeld.

### Luchtmeetnet

[Luchtmeetnet](https://www.luchtmeetnet.nl/) heeft een [open API](https://api-docs.luchtmeetnet.nl/)
met een OpenAPI-beschrijving: meetstations, metingen en de luchtkwaliteitsindex, zonder sleutel.

### CBS open data

Het [CBS](https://www.cbs.nl/nl-nl/onze-diensten/open-data) publiceert statistiek als open data,
bijvoorbeeld de [landelijke adviesprijzen voor motorbrandstoffen](https://data.overheid.nl/en/dataset/2267-motorbrandstoffen--adviesprijzen)
onder CC BY 4.0.

## Mobiliteit

### RDW Open Data

[RDW Open Data](https://opendata.rdw.nl/) publiceert voertuiggegevens zonder sleutel. De dataset
*Gekentekende voertuigen* staat als **publiek domein** gemarkeerd; ook terugroepacties zijn
beschikbaar. Home Assistant heeft een [core-integratie](https://www.home-assistant.io/integrations/rdw/).

### NS API-portaal

Op het [NS API-portaal](https://apiportal.ns.nl/) maak je een account, kies je een (open) API en
abonneer je je via het bijbehorende product. Daarna haal je bijvoorbeeld vertrektijden, storingen
en stationsinformatie op. Home Assistant gebruikt dit in de
[Nederlandse Spoorwegen-integratie](https://www.home-assistant.io/integrations/nederlandse_spoorwegen/).
Voor ander openbaar vervoer is er open data via [NDOV Loket](https://ndovloket.nl/) en
[OVapi](https://www.ovapi.nl/); voor verkeersdata [NDW](https://opendata.ndw.nu/).

## Producten en cultuur

### EU Safety Gate

[Safety Gate](https://ec.europa.eu/safety-gate-alerts/) is het Europese waarschuwingssysteem voor
gevaarlijke non-foodproducten. De weekrapporten zijn als open data beschikbaar onder
**CC0** ([data.europa.eu](https://data.europa.eu/data/datasets/rapex-rapid-alert-system-non-food)),
zonder sleutel. Denk aan een melding als een apparaat dat je bezit wordt teruggeroepen.

### Open Food Facts

[Open Food Facts](https://world.openfoodfacts.org/data) is een open database van
voedingsproducten (database onder ODbL, foto's onder CC BY-SA). De
[API-documentatie](https://openfoodfacts.github.io/openfoodfacts-server/api/) noemt limieten en
vraagt om een herkenbare User-Agent. Een mooi voorbeeld van een community-database; supermarkten
zouden hun productdata hier ook aan kunnen bijdragen.

### Rijksmuseum

Het Rijksmuseum biedt een [open API](https://data.rijksmuseum.nl/docs/) voor de collectie, zonder
sleutel. Een groot deel van de afbeeldingen is publiek domein of CC0; het
[beleid](https://data.rijksmuseum.nl/policy) beschrijft wat waarvoor geldt.

## Wat maakt deze voorbeelden goed?

Wat steeds terugkomt, en wat je ook in de [API-handreiking](handreiking.md) terugvindt:

1. **Documentatie** die openbaar en actueel is, liefst als OpenAPI.
2. **Een duidelijke licentie** bij open data (CC0 of CC BY 4.0).
3. **Gepubliceerde limieten** en nette foutmeldingen (HTTP 429 met `Retry-After`).
4. **Aangekondigde wijzigingen** en versiebeheer.
5. **Toegang zonder drempels** voor open data, en een persoonlijke, intrekbare sleutel voor
   persoonlijke data.
6. **Lokale toegang** waar het om apparaten in huis gaat.
