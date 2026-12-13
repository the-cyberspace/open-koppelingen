# API guidelines

Practical guidelines for an API that customers, citizens and developers love to build on. For Dutch
public bodies this aligns with the mandatory NL API Design Rules. See also the full
[Dutch version of the guidelines](../handreiking.md).

1. **Start small and read-only.** Pick the most requested, least sensitive data. Publish a draft
   specification and ask the community for feedback.
2. **Document with [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0)**, with examples, units and
   time zones; publish it at `<base-url>/openapi.json`; keep a public changelog; lint it
   automatically (e.g. [Spectral](https://github.com/stoplightio/spectral)).
3. **NL API Design Rules.** The [REST-API Design Rules](https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)
   are on the Dutch "comply or explain" list for public bodies; version 2.2 is published by
   [Logius](https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2/). Examples: an `API-Version`
   response header, the major version in the path (`/v1`), no trailing slashes, camelCase query keys,
   problem details for errors.
4. **Predictable REST/JSON.** Times in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) with
   offset (mind 23- and 25-hour days at DST changes), amounts with currency and VAT flag, errors as
   [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457) problem details, iCalendar
   ([RFC 5545](https://www.rfc-editor.org/rfc/rfc5545)) for calendars, caching headers.
5. <a id="consent-and-privacy"></a>**Consent and privacy.** OAuth 2.0 ([RFC 6749](https://www.rfc-editor.org/rfc/rfc6749))
   authorization code with PKCE ([RFC 7636](https://www.rfc-editor.org/rfc/rfc7636)) following the
   security BCP ([RFC 9700](https://www.rfc-editor.org/rfc/rfc9700)), plus a personal API key the
   customer creates and revokes in their account. Fine-grained scopes, an overview of connected
   apps, data minimisation. Never ask for the customer's password.
6. **Push with webhooks**, signed according to [Standard Webhooks](https://www.standardwebhooks.com/),
   carrying a reference rather than sensitive content, with retries and idempotency.
7. **Publish rate limits**; respond with HTTP 429 and `Retry-After`. Be generous enough for normal
   home use.
8. **Versioning:** [Semantic Versioning](https://semver.org/); announce deprecations well in advance
   (e.g. six months); use the `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) and
   `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) headers.
9. **Sandbox** with fake data and a demo key.
10. **Open licences** for open data: [CC0](https://creativecommons.org/publicdomain/zero/1.0/) or
    [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); avoid custom non-commercial terms.
11. **Local access** for devices in the home, with a documented local API and open standards such as
    [Matter](https://csa-iot.org/all-solutions/matter/).
12. **Security by design:** HTTPS only, the
    [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), a
    `security.txt` ([RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)) and a coordinated
    vulnerability disclosure policy.
13. **Accessible documentation** ([WCAG 2.2](https://www.w3.org/TR/WCAG22/)) in plain language, with
    copy-paste examples.
14. **Work with the community**, e.g. on a Home Assistant integration; see the
    [Integration Quality Scale](https://developers.home-assistant.io/docs/core/integration-quality-scale/).

See the [examples](../voorbeelden.md) for a fully worked, tested implementation of these points.
