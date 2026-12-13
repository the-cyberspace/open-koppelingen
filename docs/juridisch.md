# Juridische context

!!! warning "Geen juridisch advies"
    Deze pagina geeft een overzicht van regels die met open koppelingen te maken hebben, met links
    naar de officiële teksten. Het is **geen juridisch advies**. Voor een concrete situatie: vraag
    een jurist of de toezichthouder. Nagekeken op 13 december 2026.

## In het kort

| Regel | Voor wie | Waar gaat het over | Sinds |
|---|---|---|---|
| [AVG art. 20](#avg-artikel-20-recht-op-dataportabiliteit) | Iedere organisatie die persoonsgegevens verwerkt | Je eigen gegevens gestructureerd en machineleesbaar krijgen of laten doorsturen | 25 mei 2018 |
| [EU Data Act](#eu-data-act) | Fabrikanten van verbonden producten, aanbieders van gerelateerde diensten (en meer) | Gebruikers toegang tot de gegevens van hun apparaten | 12 september 2025 (deels later) |
| [Open Data-richtlijn / Who](#open-data-richtlijn-en-wet-hergebruik-van-overheidsinformatie) | Overheden en (deels) overheidsondernemingen | Hergebruik van overheidsinformatie, dynamische data via API's | Who gewijzigd per 19 juni 2024 |
| [Hoogwaardige datasets](#hoogwaardige-datasets) | Openbare lichamen | Bepaalde datasets gratis, via API, onder open licentie | 9 juni 2024 |
| [Woo](#wet-open-overheid-woo) | Overheden | Actief openbaar maken van informatie | 1 mei 2022 |
| [Energiewet](#energiewet-en-de-slimme-meter) | Energiesector | Vervangt Elektriciteitswet 1998 en Gaswet | 1 januari 2026 |

## AVG artikel 20: recht op dataportabiliteit

Artikel 20 van de [Algemene verordening gegevensbescherming](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
(Verordening (EU) 2016/679) geeft mensen het recht om persoonsgegevens die zij zelf aan een
organisatie hebben **verstrekt**, te krijgen in een **"gestructureerde, gangbare en machineleesbare
vorm"**, en die aan een andere organisatie over te dragen. Waar het technisch mogelijk is, mogen ze
vragen om de gegevens **rechtstreeks** door te sturen (art. 20 lid 2).

Voorwaarden (art. 20 lid 1):

- de verwerking berust op **toestemming** of op een **overeenkomst**; en
- de verwerking gebeurt **geautomatiseerd**.

Het recht geldt niet voor verwerkingen voor een taak van algemeen belang of openbaar gezag
(art. 20 lid 3), en mag geen afbreuk doen aan de rechten van anderen (lid 4).

**Termijn en kosten** (art. 12): de organisatie reageert **onverwijld** en in elk geval binnen
**een maand**; bij complexe of veel verzoeken kan dat met twee maanden worden
verlengd, met bericht binnen de eerste maand. Het verstrekken is in principe **kosteloos**.

**Wat betekent dit voor een API?** De AVG verplicht geen API. Maar wie klanten met een contract
(bijvoorbeeld een energiecontract) hun verbruik of bestellingen wil geven in een machineleesbare
vorm, kan dat met een API op een klantvriendelijke, veilige en schaalbare manier doen. Meer uitleg:
[Autoriteit Persoonsgegevens](https://www.autoriteitpersoonsgegevens.nl/themas/basis-avg/privacyrechten-avg/recht-op-dataportabiliteit).
Een sjabloon voor een verzoek staat in de [burgerkit](burgerkit/sjablonen.md#avg-artikel-20-verzoek).

## EU Data Act

De [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) (Verordening (EU) 2023/2854) gaat
onder meer over de gegevens die **verbonden producten** (zoals een thuisbatterij, laadpaal,
warmtepomp of slimme wasmachine) en **gerelateerde diensten** (zoals de app erbij) genereren.

**Wanneer?** Volgens artikel 50:

- de verordening is **van toepassing sinds 12 september 2025**;
- de ontwerpverplichting uit **artikel 3 lid 1** ("access by design") geldt voor verbonden
  producten en gerelateerde diensten die **na 12 september 2026** in de handel worden gebracht;
- hoofdstuk IV (oneerlijke contractvoorwaarden) geldt voor contracten na 12 september 2025, en
  vanaf 12 september 2027 ook voor bepaalde oudere contracten.

**Wat staat erin (kort):**

- **Art. 3 lid 1:** producten en diensten worden zo ontworpen dat de gegevens, met de metadata die
  nodig zijn om ze te begrijpen, **standaard, gemakkelijk, veilig, kosteloos** en in een
  **"alomvattend, gestructureerd, algemeen gebruikt en machineleesbaar formaat"** toegankelijk zijn
  voor de gebruiker, en, waar relevant en technisch haalbaar, **rechtstreeks**.
- **Art. 3 lid 2:** vóór de aankoop krijgt de gebruiker informatie over welke gegevens het product
  genereert en hoe hij erbij kan.
- **Art. 4:** heeft de gebruiker geen directe toegang, dan stelt de gegevenshouder eenvoudig
  beschikbare gegevens op verzoek ter beschikking, waar relevant en technisch haalbaar **continu en
  in realtime**.
- **Art. 5:** op verzoek van de gebruiker stelt de gegevenshouder die gegevens ook beschikbaar aan
  een **derde partij** die de gebruiker kiest (met uitzonderingen en voorwaarden).

De Data Act kent uitzonderingen (bijvoorbeeld rond bedrijfsgeheimen en beveiliging) en regels voor
kleine bedrijven. Lees voor details de [officiële tekst](https://eur-lex.europa.eu/eli/reg/2023/2854/oj)
en de [uitleg van de Europese Commissie](https://digital-strategy.ec.europa.eu/en/policies/data-act).

**Voor fabrikanten:** een gedocumenteerde (lokale) API is een voor de hand liggende manier om
gebruikers toegang te geven. Zie [fabrikanten van apparaten](voorstellen/apparaten.md).

## Open Data-richtlijn en Wet hergebruik van overheidsinformatie

De [Open Data-richtlijn](https://eur-lex.europa.eu/eli/dir/2019/1024/oj) (Richtlijn (EU) 2019/1024)
gaat over hergebruik van overheidsinformatie. Nederland heeft haar omgezet in de
[Wet hergebruik van overheidsinformatie](https://wetten.overheid.nl/BWBR0036795) (Who); de wijziging
trad volgens de [Rijksoverheid](https://www.rijksoverheid.nl/actueel/nieuws/2024/06/24/inwerkingtreding-wet-implementatie-open-data-richtlijn)
in werking op **19 juni 2024** ([Stb. 2024, 164](https://zoek.officielebekendmakingen.nl/stb-2024-164.html)).

Belangrijke punten uit de richtlijn:

- documenten beschikbaar in **open, machineleesbare** formaten, met metadata (art. 5 lid 1);
- lidstaten moedigen **"open door ontwerp en door standaardinstellingen"** aan (art. 5 lid 2);
- **dynamische gegevens** worden onmiddellijk na verzameling beschikbaar gesteld via **passende
  API's** en, waar van toepassing, als bulkdownload (art. 5 lid 5);
- hergebruik is in principe **kosteloos**, met beperkte uitzonderingen (art. 6).

Volgens de Rijksoverheid vallen sinds de wijziging ook **overheidsondernemingen** deels onder de
Who, en geldt een inspanningsverplichting om **broncode** van overheidssoftware herbruikbaar te
maken. Uitleg voor overheden staat op [open-overheid.nl](https://open-overheid.nl/) (handleiding herziene Who).

**Voor gemeenten en afvalinzamelaars:** een afvalkalender als open data met een API past precies
in deze lijn. Werkt een gemeente met een private inzamelaar of softwareleverancier, dan kan zij
openheid van de data in het contract vastleggen.

### Hoogwaardige datasets

De [uitvoeringsverordening (EU) 2023/138](https://eur-lex.europa.eu/eli/reg_impl/2023/138/oj)
wijst **hoogwaardige datasets** aan in zes categorieën (geospatiaal, aardobservatie en milieu,
meteorologie, statistiek, bedrijven en eigendom van bedrijven, mobiliteit). Ze is van toepassing
16 maanden na inwerkingtreding, dat is vanaf **9 juni 2024**. Deze datasets moeten onder meer
beschikbaar zijn onder **CC0, CC BY 4.0 of een gelijkwaardige of minder beperkende open licentie**
(art. 4 lid 3), en volgens de bijlage via API's en bulkdownload.

## Wet open overheid (Woo)

De Woo geldt sinds **1 mei 2022** ([Rijksoverheid](https://www.rijksoverheid.nl/onderwerpen/wet-open-overheid-woo),
[wettekst](https://wetten.overheid.nl/BWBR0045754)). Overheden moeten zoveel mogelijk informatie
openbaar maken, ook uit zichzelf (actieve openbaarmaking). De Woo gaat over informatie en
documenten, niet specifiek over API's, maar een open API of open dataset is een praktische manier om
informatie actief en herbruikbaar beschikbaar te maken.

## NL API Design Rules

Voor overheden staan de [REST-API Design Rules](https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)
op de lijst **"pas toe of leg uit"** van het Forum Standaardisatie, net als de
[OpenAPI Specification](https://www.forumstandaardisatie.nl/open-standaarden/openapi-specification).
Zie de [API-handreiking](handreiking.md#nl-api-design-rules).

## Energiewet en de slimme meter

- De **Energiewet** is op **1 januari 2026** in werking getreden en vervangt de Elektriciteitswet
  1998 en de Gaswet ([ACM](https://www.acm.nl/nl/publicaties/acm-stelt-nieuwe-codes-elektriciteit-en-gas-vast-onder-de-energiewet)).
  Volgens de ACM blijven onder meer de meetcodes en de Informatiecode elektriciteit en gas voorlopig
  in hun huidige vorm gelden. Wat de Energiewet precies betekent voor toegang tot meetgegevens via
  API's, laten we hier bewust open; dat hangt af van nadere regelgeving.
- De **P1-poort** van de slimme meter is een lokale poort waarop de bewoner zelf het actuele
  verbruik kan uitlezen. De technische specificatie publiceert
  [Netbeheer Nederland](https://www.netbeheernederland.nl/sites/default/files/2024-02/dsmr_5.0.2_p1_companion_standard.pdf)
  (DSMR P1 Companion Standard). Dat is geen API van een leverancier, maar wel een mooi voorbeeld van
  open en lokaal.

## Wat dit níet betekent

- Een organisatie is niet automatisch verplicht om een **API** te bouwen. De regels gaan over
  toegang tot gegevens; een API is vaak de beste manier, maar niet de enige.
- Gebruik deze pagina in brieven dus als **achtergrond** ("dit sluit aan bij..."), niet als eis.
  Zie de toon in de [burgerkit](burgerkit/index.md).
