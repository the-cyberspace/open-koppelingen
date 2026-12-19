# Open koppelingen

**Open API's voor een slim en open thuis.**

Steeds meer mensen gebruiken thuis software als [Home Assistant](https://www.home-assistant.io/)
om energie te besparen, de afvalkalender niet te vergeten of te zien wanneer stroom goedkoop en
groen is. Dat werkt het best als organisaties hun gegevens aanbieden via een **open,
gedocumenteerde koppeling (API)**. Deze site helpt organisaties én burgers daarbij.

## Zo ziet dat eruit

![Home Assistant-dashboard met sensoren uit de voorbeeld-API's: stroomprijs nu, goedkoopste kwartier, leveringstarief, termijnbedrag, verbruik en teruglevering van gisteren, en de afvalkalender met de komende ophaaldagen. Alle data is fictief.](images/voorbeeld-dashboard-light.png#only-light)
![Home Assistant-dashboard met sensoren uit de voorbeeld-API's: stroomprijs nu, goedkoopste kwartier, leveringstarief, termijnbedrag, verbruik en teruglevering van gisteren, en de afvalkalender met de komende ophaaldagen. Alle data is fictief.](images/voorbeeld-dashboard-dark.png#only-dark)

*Een echte Home Assistant (2026.12) met data uit de [voorbeeld-API's](voorbeelden.md) van dit
project. Alle data is fictief.*

- **Links** zie je wat een energieleverancier met een kleine klant-API mogelijk maakt: de actuele
  prijs, het goedkoopste kwartier van vandaag, het contracttarief en het verbruik van gisteren.
- **Rechts** staat een afvalkalender als open data. Home Assistant stuurt de avond van tevoren een
  herinnering: "Morgen wordt opgehaald: GFT."

Niemand hoeft daarvoor een website na te bootsen of een app te kraken. De organisatie houdt de
regie: zij bepaalt wat er in de API staat, en de klant bepaalt met wie hij zijn gegevens deelt.

![Schema: een organisatie biedt een gedocumenteerde open API aan, met toestemming van de klant, webhooks en een open licentie; Home Assistant, apps, onderzoekers en buurtinitiatieven bouwen erop.](images/schema-open-koppelingen-light.png#only-light){ width="1200" height="479" }
![Schema: een organisatie biedt een gedocumenteerde open API aan, met toestemming van de klant, webhooks en een open licentie; Home Assistant, apps, onderzoekers en buurtinitiatieven bouwen erop.](images/schema-open-koppelingen-dark.png#only-dark){ width="1200" height="479" }

## Waar wil je beginnen?

<div class="grid cards" markdown>

- :material-office-building: **Ik vertegenwoordig een organisatie**

    ---

    Waarom zou je dit doen, en hoe pak je het aan?

    [:octicons-arrow-right-24: Waarom een open API?](waarom.md) ·
    [Voorstellen per sector](voorstellen/index.md) ·
    [API-handreiking](handreiking.md)

- :material-account-group: **Ik wil een organisatie om een koppeling vragen**

    ---

    Kant-en-klare, vriendelijke brieven en tips.

    [:octicons-arrow-right-24: Burgerkit](burgerkit/index.md) ·
    [Tracker van verzoeken](tracker.md)

- :material-code-braces: **Ik ben ontwikkelaar**

    ---

    OpenAPI-specificaties, een mock-server en Home Assistant-voorbeelden die echt werken.

    [:octicons-arrow-right-24: Voorbeelden](voorbeelden.md) ·
    [Goede voorbeelden uit de praktijk](goede-voorbeelden.md)

- :material-scale-balance: **Ik werk aan beleid of recht**

    ---

    AVG, Data Act, Open Data-richtlijn en Woo op een rij. Geen juridisch advies.

    [:octicons-arrow-right-24: Juridische context](juridisch.md)

</div>

## Uitgangspunten

1. **Positief en uitnodigend.** We vragen, we eisen niet. Veel organisaties doen al mooie dingen;
   die laten we graag zien.
2. **Toestemming en privacy voorop.** Persoonsgegevens alleen met toestemming van de klant zelf, en
   die toestemming is altijd in te trekken.
3. **Feitelijk.** Elke bewering heeft een bron. Klopt er iets niet? [Meld het](https://github.com/the-cyberspace/open-koppelingen/issues/new/choose).
4. **Open.** De inhoud is [CC BY 4.0](over.md#licentie), de code MIT. Hergebruik is welkom.

*English? Read the [English pages](en/index.md).*
