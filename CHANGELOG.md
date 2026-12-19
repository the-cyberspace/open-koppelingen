# Changelog

All notable changes to this project. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/) for the example APIs.

## [Unreleased]

### Added

- Proposals: water boards (irrigation and water-abstraction bans, works), device hubs and bridges
  (Matter for every device type, documented local API), and filament and 3D printers (open NFC
  tags, open product data). Municipalities: Signalen as an example of open-source reporting software.

### Changed

- Tracker: status of the first round of requests updated (Albert Heijn in progress, Zonneplan no
  public API for now).

- Everything on GitHub itself is now in English: README (English first, with a link to the Dutch
  website), contributing guide (`CONTRIBUTING.md`, Dutch version in `CONTRIBUTING.nl.md`), security
  policy, changelog, citation file, issue and pull request templates, and CI job names. The website
  stays Dutch first, with the English core pages.

## [1.0.0] - 2026-12-13

### Added

- Website (MkDocs Material) with the vision, a business case per sector, good examples, proposals
  per sector, API guidelines, legal context, a citizen kit and a tracker.
- English versions of the core pages.
- Example specifications (OpenAPI 3.1) for usage and tariffs, and for the waste collection
  calendar.
- Mock server, Home Assistant package, example integration and webhook receiver.
- CI: markdownlint, link check, OpenAPI validation (openapi-spec-validator, Spectral, ADR checker),
  pytest, hassfest and a smoke test in a real Home Assistant.
