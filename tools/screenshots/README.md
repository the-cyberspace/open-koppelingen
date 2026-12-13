# README images

The images in `docs/images/` (README and website) are made with `tools/screenshots.py` (page helpers in `tools/screenshots_page.js`) from the description in `tools/screenshots/shots.json`. Every
image exists twice, `<name>-light.png` and `<name>-dark.png`, rendered with the default Home Assistant theme in light
and dark mode. The README shows the right one with `<picture>` and `prefers-color-scheme`.

Style, the same in all repositories of the-cyberspace:

- 1200 CSS pixels wide including a 32 px margin in the page colour, device scale factor 2 (2400 px PNG files);
- cards in a grid with a 16 px gap and equal heights per row; nothing cut off, no browser chrome, no scroll bars;
- only public demo locations or generated demo data, never personal data;
- metadata stripped and the files optimised (lossless first, a 256-colour palette only above 250 KB).

## How to make them again

1. Start a **throwaway** Home Assistant test instance (for example the `ghcr.io/home-assistant/home-assistant`
   container with an empty configuration) and finish onboarding with language English. Never use your own Home
   Assistant: the script overwrites the dashboard `readme-shots` and may post demo states.
2. Set it up as described under "Test instance" below, and create a long-lived access token (profile → Security).
3. Run, with Playwright (Chromium) and Pillow installed (imagequant and pyoxipng are optional):

   ```bash
   HA_URL=http://test-ha:8123 HA_TOKEN=<token of the test instance> python3 tools/screenshots.py --spec tools/screenshots/shots.json
   ```

   `--only <name>` renders one image, `--optimize` only re-optimises the PNG files.
4. Look at every image in light and dark before you commit.

## Test instance

- Start the mock server in the test instance: `python3 examples/mock-server/mock_server.py --port 8080`.
- Copy `examples/home-assistant/custom_components/open_koppelingen_voorbeeld` and the package
  `examples/home-assistant/packages/open_koppelingen_voorbeeld.yaml` (with `MOCK_HOST` replaced by `127.0.0.1:8080`,
  and `open_koppelingen_token: "Bearer demo-token"` in `secrets.yaml`), restart, and add the example integration
  with base URL `http://127.0.0.1:8080/energy/v1` and token `demo-token`. All data is fictitious.
- The schema images come from `tools/screenshots/schema.html` (Dutch and English) and need no Home Assistant.
- The dashboard image uses the Dutch interface (`"language": "nl"` in the description).
