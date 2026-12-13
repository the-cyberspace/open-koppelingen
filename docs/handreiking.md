# API-handreiking

Praktische richtlijnen voor een API waar klanten, burgers en ontwikkelaars graag op bouwen. Voor
overheden sluit dit aan op de verplichte [NL API Design Rules](#nl-api-design-rules); voor
bedrijven is het een bewezen startpunt. Onderaan staat een [checklist](#checklist).

## 1. Begin klein en alleen-lezen

- Kies de gegevens waar het vaakst om gevraagd wordt en die het minst gevoelig zijn.
- Begin **alleen-lezen**. Schrijven (bijvoorbeeld de boodschappenlijst aanvullen, een laadpaal
  starten) komt later, met extra scopes en bevestiging.
- Publiceer een conceptspecificatie en vraag de community om feedback voordat je bouwt.

## 2. Documenteer met OpenAPI 3.1

- Beschrijf de API in een [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0)-bestand en publiceer
  het, bij voorkeur op `<basis-URL>/openapi.json`. Daarmee kunnen ontwikkelaars documentatie lezen,
  testen en code genereren.
- **Versie 3.0 of 3.1?** Op de lijst "pas toe of leg uit" van het Forum Standaardisatie staat nu
  [OpenAPI 3.0](https://www.forumstandaardisatie.nl/open-standaarden/openapi-specification); volgens
  dezelfde pagina krijgt versie 3.1 die status per 1 januari 2027. De voorbeelden hier gebruiken 3.1,
  onder meer omdat die webhooks kan beschrijven en volledig JSON Schema gebruikt. De ADR-checker
  geeft daarom een waarschuwing (geen fout).
- Geef bij elk endpoint een voorbeeld-response en beschrijf eenheden (kWh, EUR, m³) en tijdzones.
- Houd een openbare changelog bij.
- Valideer de specificatie automatisch, bijvoorbeeld met
  [Spectral](https://github.com/stoplightio/spectral) of de
  [ADR-linter](https://developer.overheid.nl/kennisbank/api-ontwikkeling/tools/api-design-rules-linter)
  van de overheid. Dit project doet dat in de [CI](voorbeelden.md#zo-is-het-getest).

### NL API Design Rules

De [REST-API Design Rules](https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)
staan op de lijst van het Forum Standaardisatie als **verplicht ("pas toe of leg uit")** voor
overheden en (semi-)publieke instellingen. Versie 2.2 is gepubliceerd door
[Logius](https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2/). Uitleg, een
[cheat sheet](https://developer.overheid.nl/kennisbank/api-ontwikkeling/standaarden/api-design-rules/cheat-sheet)
en tools staan op [developer.overheid.nl](https://developer.overheid.nl/kennisbank/api-ontwikkeling/standaarden/api-design-rules).
Ook voor bedrijven zijn ze een goede leidraad. Een paar die direct in de voorbeelden terugkomen:

- de API publiceert een OpenAPI-beschrijving;
- elke response bevat de header `API-Version` met de volledige versie;
- het hoofdversienummer staat in het pad (`/v1`);
- geen afsluitende slash in paden; resources heten naar zelfstandige naamwoorden.

## 3. Voorspelbare REST/JSON

- **JSON** voor data, **iCalendar** ([RFC 5545](https://www.rfc-editor.org/rfc/rfc5545)) voor
  agenda's (afvalkalender, werkzaamheden), **GeoJSON** voor kaartdata.
- **Tijden** in ISO 8601 / [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) mét tijdzone-offset.
  Let op dagen met 23 of 25 uur bij de overgang naar en van zomertijd: de
  [mock-server](voorbeelden.md) geeft dan 92 of 100 kwartieren.
- **Bedragen** met valuta en een duidelijke vermelding of btw is inbegrepen.
- **Fouten** volgens [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457) (`application/problem+json`)
  met een begrijpelijke `detail`.
- **HTTP** zoals bedoeld ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)): `GET` verandert
  niets, statuscodes kloppen.
- **Caching** met `Cache-Control` en `ETag` ([RFC 9111](https://www.rfc-editor.org/rfc/rfc9111)),
  zodat clients niet onnodig ophalen.

## 4. Toestemming en privacy {#toestemming-en-privacy}

Voor persoonlijke gegevens bepaalt de **klant** met wie hij ze deelt.

- Gebruik **OAuth 2.0** ([RFC 6749](https://www.rfc-editor.org/rfc/rfc6749)) met de Authorization
  Code-flow en **PKCE** ([RFC 7636](https://www.rfc-editor.org/rfc/rfc7636)), en volg de actuele
  beveiligingsadviezen ([RFC 9700](https://www.rfc-editor.org/rfc/rfc9700)). Voor apparaten zonder
  browser bestaat de Device Authorization Grant ([RFC 8628](https://www.rfc-editor.org/rfc/rfc8628)).
  Overheden hebben het [NL GOV Assurance profile for OAuth 2.0](https://www.forumstandaardisatie.nl/open-standaarden/nl-gov-assurance-profile-oauth-20).
- Bied daarnaast een **persoonlijke API-sleutel** die de klant zelf aanmaakt in de klantomgeving.
  Dat is voor thuisgebruik (Home Assistant op een eigen server) vaak het eenvoudigst.
- Werk met **scopes** (bijvoorbeeld `tariffs:read` los van `usage:read`), zodat de klant precies
  kiest wat hij deelt.
- Toon in de klantomgeving een **overzicht van gekoppelde apps en sleutels**, met per stuk een knop
  om in te trekken.
- **Nooit** het wachtwoord van de klant vragen of opslaan in software van derden.
- Deel alleen wat nodig is (dataminimalisatie) en log wie wat opvraagt.

## 5. Push: webhooks

Laat clients niet elke minuut vragen "is er iets nieuws?". Stuur een bericht als er iets verandert:
nieuwe prijzen, een tariefwijziging, een storing.

- Onderteken berichten volgens [Standard Webhooks](https://www.standardwebhooks.com/): headers
  `webhook-id`, `webhook-timestamp` en `webhook-signature` (HMAC-SHA256). De ontvanger controleert
  de handtekening en de tijd (tegen herhaalaanvallen). Zie de
  [voorbeeld-ontvanger](voorbeelden.md#webhooks).
- Stuur een **verwijzing** ("prijzen voor 14 december zijn er"), geen gevoelige inhoud; de client
  haalt de details op via de API.
- Probeer opnieuw met oplopende pauzes als de ontvanger niet bereikbaar is; gebruik het
  `webhook-id` om dubbele berichten te herkennen.
- OpenAPI 3.1 kan webhooks beschrijven (`webhooks:`), zoals in de
  [voorbeeld-specificatie](voorbeelden.md#energie-verbruik-en-tarieven).
- Alternatieven voor realtime data: Server-Sent Events of MQTT.

## 6. Limieten en eerlijk gebruik

- **Publiceer de limieten** (per sleutel of per IP, per endpoint).
- Antwoord bij overschrijding met **HTTP 429** en een `Retry-After`-header. Clients wachten dan,
  en bij herhaling steeds langer.
- Wees ruim genoeg voor normaal thuisgebruik: een paar verzoeken per kwartier per huishouden.
- [Energy-Charts](goede-voorbeelden.md#energy-charts) en het
  [KNMI](goede-voorbeelden.md#knmi-data-platform) laten zien hoe je dit helder opschrijft.

## 7. Versiebeheer en wijzigingen

- [Semantic Versioning](https://semver.org/): een brekende wijziging betekent een nieuwe
  hoofdversie (`/v2`), de oude blijft een tijd bestaan.
- **Kondig uitfasering vooraf aan**, bijvoorbeeld minstens zes maanden, en markeer endpoints met
  `deprecated: true` in OpenAPI en de headers `Deprecation`
  ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) en `Sunset`
  ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)).
- Voeg velden toe zonder iets te breken; clients negeren onbekende velden.

## 8. Sandbox en testdata

- Bied een **testomgeving met nepdata** en een demo-sleutel, zodat ontwikkelaars kunnen bouwen
  zonder klantgegevens. De [mock-server](voorbeelden.md#mock-server) van dit project is daar een
  klein voorbeeld van.
- Zorg dat de sandbox dezelfde specificatie volgt als productie.

## 9. Open licenties voor open data

- Kies een **standaardlicentie**: [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.nl)
  (geen voorwaarden) of [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.nl)
  (bronvermelding). Zet de licentie in de documentatie én in de OpenAPI (`info.license`).
- Voor hoogwaardige overheidsdatasets schrijft de Europese uitvoeringsverordening CC0, CC BY 4.0 of
  een gelijkwaardige of minder beperkende open licentie voor (zie [juridisch](juridisch.md#hoogwaardige-datasets)).
- Vermijd eigen licentieteksten met beperkingen als "alleen niet-commercieel": die maken hergebruik
  in open-sourcesoftware lastig.

## 10. Lokale toegang voor apparaten

- Apparaten in huis horen ook zonder internet te werken en via het eigen netwerk bereikbaar te zijn
  met een gedocumenteerde API.
- Laat de gebruiker lokale toegang zelf aanzetten en koppelen (knop op het apparaat, eenmalige
  code), en gebruik een token per koppeling.
- Gebruik open standaarden waar ze bestaan (Matter, de P1-poort). Zie
  [fabrikanten van apparaten](voorstellen/apparaten.md).

## 11. Security by design

- Alleen HTTPS; geen geheimen in URL's; sleutels met een beperkte geldigheid en scope.
- Controleer de [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/),
  met name autorisatie per object: een klant mag alleen zijn eigen gegevens zien.
- Publiceer een `security.txt` ([RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)) en een
  beleid voor het melden van kwetsbaarheden (coordinated vulnerability disclosure, zie het
  [NCSC](https://www.ncsc.nl/contact/kwetsbaarheid-melden)).
- Log en monitor misbruik, maar sla niet meer persoonsgegevens op dan nodig.

## 12. Toegankelijk en begrijpelijk

- Documentatie in duidelijke taal, met voorbeelden die je kunt kopiëren.
- Maak het ontwikkelaarsportaal toegankelijk volgens [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
  (voor overheden: [digitoegankelijk.nl](https://www.digitoegankelijk.nl/)).
- Bied zowel Nederlands als Engels als je ook buitenlandse ontwikkelaars wilt bereiken.

## 13. Werk samen met de community

- Vermeld een contactadres of forum voor ontwikkelaars.
- Een integratie in Home Assistant kan door de community of door de organisatie zelf worden
  onderhouden. De [Integration Quality Scale](https://developers.home-assistant.io/docs/core/integration-quality-scale/)
  laat zien wat een goede integratie vraagt; een stabiele, gedocumenteerde API maakt dat veel makkelijker.

## Checklist

- [ ] OpenAPI 3.1-specificatie gepubliceerd en automatisch gevalideerd
- [ ] Licentie vermeld (open data: CC0 of CC BY 4.0)
- [ ] Persoonlijke data alleen met toestemming (OAuth 2.0 + PKCE of persoonlijke sleutel), per scope, intrekbaar
- [ ] Overzicht van gekoppelde apps in de klantomgeving
- [ ] Tijden met tijdzone, bedragen met valuta en btw-vermelding, eenheden gedocumenteerd
- [ ] Fouten als `application/problem+json`
- [ ] Limieten gepubliceerd; HTTP 429 met `Retry-After`
- [ ] Versie in pad en `API-Version`-header; uitfasering vooraf aangekondigd
- [ ] Webhooks ondertekend (Standard Webhooks) met herhaalpogingen
- [ ] Sandbox met nepdata en demo-sleutel
- [ ] Lokale API voor apparaten in huis
- [ ] `security.txt` en meldbeleid voor kwetsbaarheden
- [ ] Toegankelijke documentatie met voorbeelden
- [ ] Contactpunt voor ontwikkelaars en een openbare changelog
