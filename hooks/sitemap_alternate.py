"""MkDocs-hook: het taalmenu (extra.alternate) haalt sitemap.xml op onder elke taal-URL.

De Engelse pagina's staan in dezelfde site (docs/en/), dus er is maar één sitemap. Zonder kopie in en/ geeft
het taalmenu een 404 in de browserconsole.
"""

import pathlib
import shutil


def on_post_build(config, **kwargs):
    site = pathlib.Path(config["site_dir"])
    bron = site / "sitemap.xml"
    if bron.is_file() and (site / "en").is_dir():
        shutil.copyfile(bron, site / "en" / "sitemap.xml")
