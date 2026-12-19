# Fabrikanten van apparaten

Thuisbatterijen, omvormers, laadpalen, warmtepompen, wasmachines, e-bikes: steeds meer apparaten
zijn "verbonden". Gebruikers willen ze graag samen laten werken in één systeem.

## Wat helpt het meest

1. **Een gedocumenteerde lokale API** via het eigen netwerk (bijvoorbeeld REST, MQTT, Modbus TCP),
   zonder verplichte cloud. Het apparaat blijft werken als de cloud of het bedrijf stopt.
2. **Open standaarden** waar ze bestaan, zoals [Matter](https://csa-iot.org/all-solutions/matter/)
   voor slimme-huisapparaten, of de P1-poort voor de slimme meter.
3. **Een officiële cloud-API** met een persoonlijke, intrekbare sleutel, voor wie dat wil.
4. **Toegang tot de eigen gegevens** in een gestructureerd, machineleesbaar formaat. Dat is
   ook waar de [EU Data Act](../juridisch.md#eu-data-act) over gaat.

## Voorbeeld-endpoints (lokaal)

```text
GET  http://<apparaat>/api/v1/state          actuele toestand en metingen
GET  http://<apparaat>/api/v1/info           model, firmwareversie, API-versie
POST http://<apparaat>/api/v1/setpoints      instellingen wijzigen (na koppelen met een knop)
```

Laat een gebruiker lokale toegang zelf aanzetten (bijvoorbeeld met een knop op het apparaat of in
de app) en gebruik een token per koppeling.

## Hubs en bruggen

Veel merken leveren een eigen hub of gateway. Die hub kent alle apparaten al, en is daarmee de
natuurlijke plek voor een open koppeling.

- **Matter-brug voor alle apparaattypen**, niet alleen voor lampen: ook sensoren, schakelaars,
  stekkers, gordijnen en luchtreinigers.
- **Een gedocumenteerde lokale API** naast Matter, met versienummer en wijzigingslog, zodat
  integraties niet afhangen van nagebootst app-verkeer dat bij elke firmware-update kan breken.
- **Een duidelijk beleid** voor bestaande community-integraties: liever samenwerken dan blokkeren.

## Filament en 3D-printers

Steeds meer filamentspoelen hebben een NFC-tag. Als die tag een open formaat gebruikt, kan elke
printer, slicer en voorraadsysteem (bijvoorbeeld [Spoolman](https://github.com/Donkie/Spoolman))
hem lezen.

| Gegevens | Wat mensen ermee kunnen |
|---|---|
| Materiaal, kleur, temperaturen en gewicht op de NFC-tag in een open formaat, zoals [OpenPrintTag](https://specs.openprinttag.org/) | Spoel erin, printer en voorraad weten meteen wat het is |
| Productgegevens als open dataset (per artikelnummer: materiaal, kleurcode, aanbevolen temperaturen, droogadvies) | Slicer-profielen en voorraadbeheer zonder overtypen |
| Veiligheidsbladen en terugroepacties in een vaste, machineleesbare vorm | Een melding als een gekochte partij wordt teruggeroepen |

Een open formaat werkt met printers van elk merk en voorkomt dat spoelen alleen in één
printer "slim" zijn.

## Veiligheid

- Geen standaardwachtwoorden; koppelen alleen met fysieke bevestiging of een eenmalige code.
- Firmware-updates en een openbaar adres voor kwetsbaarheidsmeldingen (zie `security.txt`,
  [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)).
- Volg de Europese basisnorm voor IoT-beveiliging
  [ETSI EN 303 645](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf).

## Goede voorbeelden

Zie de [P1-poort](../goede-voorbeelden.md#p1-poort-slimme-meter) en de
[lokale API van HomeWizard](../goede-voorbeelden.md#homewizard-lokale-api).
