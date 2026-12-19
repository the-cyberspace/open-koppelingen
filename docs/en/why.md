# Why an open API?

An API is a fixed, documented way for computers to exchange data. An **open** API has public
documentation and anyone (with consent where needed) can build on it.

| Benefit | How |
|---|---|
| **Fewer customer-service questions** | Customers see what they need at the moment it matters: their tariff, the collection day, an outage. |
| **Predictable traffic** | Without an API, people scrape websites and imitate apps. That causes load peaks and breaks on every change. An API with limits is predictable. |
| **Innovation without development cost** | The community builds integrations, dashboards and automations. Home Assistant itself lists over 1600 integrations, largely built and maintained by volunteers. |
| **Energy transition** | Shifting consumption to sunny and windy moments only works if devices and people know prices and supply. |
| **Trust** | Showing customers what you know and letting them choose who to share it with builds trust. |
| **Ready for regulation** | GDPR, the EU Data Act and the Open Data Directive all point in the same direction: structured, machine-readable access to data. See [legal context](legal.md). |

## By sector

- **Energy suppliers:** tariffs, dynamic prices, usage, monthly instalment, with customer consent.
- **Grid operators:** outages and planned maintenance per postcode area, as open data.
- **Municipalities and waste collectors:** the waste collection calendar per address, as JSON and iCal.
- **Water utilities and water boards:** water hardness per postcode, outages, measurements,
  irrigation and water-abstraction bans.
- **Supermarkets and retailers:** shopping list, product information, recalls for purchased products.
- **Transport operators:** departures, disruptions, shared bikes; fuel and charging prices.
- **Housing associations:** repair request status, planned works, installation data.
- **Device manufacturers:** a documented **local** API, open standards (Matter bridges for every
  device type, open NFC tags for filament spools), and access to the user's own data (EU Data Act).

The Dutch pages give details per sector: [voorstellen per sector](../voorstellen/index.md), and
existing good examples: [goede voorbeelden](../goede-voorbeelden.md) (Energy-Charts, KNMI, PDOK,
RDW, NS, Tibber and others, with licence, access and limits).

## Common questions

**Isn't this expensive?** A first version can be small: read-only, a few endpoints, a personal
key. Many organisations already have this data in an internal API for their own app.

**What about privacy?** Personal data only for the customer or whoever they authorise, revocable at
any time. See the [guidelines](guidelines.md#consent-and-privacy).

**Do we need to open everything at once?** No. Start with what is most requested and least
sensitive, then expand based on feedback.
