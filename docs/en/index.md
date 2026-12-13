# Open APIs for the open smart home

**Open koppelingen** ("open connections") helps companies and public bodies offer **open,
documented APIs and open data**, so that people and the open-source community, such as
[Home Assistant](https://www.home-assistant.io/), can build useful things with them.

The project started in the Netherlands, so most pages are in Dutch. The core pages are available
in English:

- [Why an open API?](why.md): the business case for organisations.
- [API guidelines](guidelines.md): how to build an API people love to build on.
- [Legal context](legal.md): GDPR Art. 20, the EU Data Act and the Open Data Directive (not legal advice).
- [Citizen kit](citizen-kit.md): friendly request templates.
- [Examples](../voorbeelden.md) (Dutch text, code in English): two OpenAPI 3.1 specifications, a
  mock server, a Home Assistant package, an example integration and a signed-webhook receiver,
  all tested in CI, including in a real Home Assistant.

![Schema: an organisation offers a documented open API with customer consent, webhooks and an open licence; Home Assistant, apps, researchers and community projects build on it.](../images/schema-open-apis-en-light.png#only-light)
![Schema: an organisation offers a documented open API with customer consent, webhooks and an open licence; Home Assistant, apps, researchers and community projects build on it.](../images/schema-open-apis-en-dark.png#only-dark)

## What it looks like

![Home Assistant dashboard (Dutch interface) showing the current electricity price, cheapest quarter-hour, usage and feed-in of yesterday, and the upcoming waste collections. All data is fictitious.](../images/voorbeeld-dashboard-light.png#only-light)
![Home Assistant dashboard (Dutch interface) showing the current electricity price, cheapest quarter-hour, usage and feed-in of yesterday, and the upcoming waste collections. All data is fictitious.](../images/voorbeeld-dashboard-dark.png#only-dark)

*A real Home Assistant (2026.12) showing data from this project's example APIs (fictitious data,
Dutch interface).* Left: what an energy supplier can offer with a small customer API. Right: a
waste collection calendar as open data, with a reminder the evening before.

## Principles

1. **Positive and inviting.** We ask, we do not demand.
2. **Consent and privacy first.** Personal data only with the customer's own, revocable consent.
3. **Factual.** Every claim has a source.
4. **Open.** Content is CC BY 4.0, code is MIT.
