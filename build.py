#!/usr/bin/env python3
"""Bouwt zelfstandige pagina's in dist/: NLDD-script, CSS, lettertypen en logo's worden ingebed.

De NLDD-pagina's (PAGES) laden NLDD van esm.sh. De versie in dist/ heeft
geen externe bronnen nodig en werkt als los bestand, op elke webserver en zonder internet.

Gebruik: python3 build.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).parent
VENDOR = ROOT / 'vendor' / 'nldd'
DIST = ROOT / 'dist'
PAGES = ['index.html', 'roadmap.html', 'eherkenning.html', 'digid.html', 'ebw.html', 'european-business-wallet-landschap.html', 'ebw-machtigen.html', 'ebw-inloggen.html', 'webuild.html', 'eherkenning-aansluiten.html', 'eherkenning-machtigen.html', 'eherkenning-dienstencatalogus.html', 'eherkenning-inloggen.html', 'eherkenning-dienstbemiddeling.html', 'eherkenning-moza-portaal.html', 'dienstbemiddeling-statisch.html', 'dienstbemiddeling-dynamisch.html', 'inloggen.html', 'platform-flow.html']
COMMENTS_JS = '<script type="module" src="opmerkingen.js"></script>'
TERMS_JS = '<script defer src="begrippen.js"></script>'
STEPS_JS = '<script type="module" src="stappen-presentatie.js"></script>'

CDN_CSS = '<link rel="stylesheet" href="https://esm.sh/@nldd/design-system@0.8.99/dist/css/global.css">'
CDN_JS = '<script type="module" src="https://esm.sh/@nldd/design-system@0.8.99"></script>'
MIME = {'.woff2': 'font/woff2', '.png': 'image/png', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg'}


def data_uri(path: Path) -> str:
    return f'data:{MIME[path.suffix]};base64,{base64.b64encode(path.read_bytes()).decode()}'


def inline_css(path: Path) -> str:
    """Lost @import-regels recursief op en zet lettertypen om naar data-URI's."""
    css = path.read_text()
    css = re.sub(r'@import\s+"([^"]+)";', lambda m: inline_css((path.parent / m.group(1)).resolve()), css)
    css = re.sub(r"url\('(\.\./fonts/[^']+)'\)", lambda m: f"url('{data_uri((path.parent / m.group(1)).resolve())}')", css)
    return css


def main() -> None:
    css = inline_css(VENDOR / 'css' / 'global.css')
    js = (VENDOR / 'design-system.bundle.mjs').read_text()
    comments = (ROOT / 'opmerkingen.js').read_text()
    terms = (ROOT / 'begrippen.js').read_text()
    steps = (ROOT / 'stappen-presentatie.js').read_text()
    assert '</script' not in js.lower(), 'bundel bevat </script>, kan niet inline'
    for naam, inhoud in (('opmerkingen.js', comments), ('begrippen.js', terms), ('stappen-presentatie.js', steps)):
        assert '</script' not in inhoud.lower() and '<script' not in inhoud.lower(), f'{naam} bevat een script-tag, kan niet inline'
    DIST.mkdir(exist_ok=True)
    for name in PAGES:
        html = (ROOT / name).read_text()
        assert CDN_CSS in html and CDN_JS in html, f'{name}: CDN-verwijzingen niet gevonden'
        html = html.replace(CDN_CSS, f'<style>\n{css}\n</style>')
        html = html.replace(CDN_JS, f'<script type="module">\n{js}\n</script>')
        html = html.replace(COMMENTS_JS, f'<script type="module">\n{comments}\n</script>')
        html = html.replace(TERMS_JS, f'<script>\n{terms}\n</script>')
        html = html.replace(STEPS_JS, f'<script type="module">\n{steps}\n</script>')
        html = re.sub(r'(logos|avatars|schermen|icons)/([\w.-]+\.(?:png|svg|jpg))', lambda m: data_uri(ROOT / m.group(1) / m.group(2)), html)
        (DIST / name).write_text(html)
        print(f'dist/{name}: {len(html) / 1024 / 1024:.1f} MB')


if __name__ == '__main__':
    main()
