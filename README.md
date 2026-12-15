# MOZa - roadmap inlog- en machtigingsmiddelen

Rollende concept-roadmap voor MijnOverheid Zakelijk (MOZa): hoe DigiD, eHerkenning, de EDI-wallet en de European Business Wallet (EBW) per tertiaal beschikbaar komen, vanaf het tertiaal van nu met ongeveer drie jaar in beeld, met externe kaders, het MOZa portaal en verkenningen.

**Status: concept.** De planning is indicatief; tertialen na 2028 zijn richtinggevend.

Online: https://roadmap-moza.rijksapp.dev (ZAD-project `mr-7qd`). Het EBW-landschap is openbaar; de rest staat achter SSO Rijk. Werkafspraken voor Claude Code staan in `CLAUDE.md`.

## Opbouw

| Bestand | Inhoud |
|---|---|
| `index.html` | De roadmap. Alle inhoud (sporen, releases, kaders, tabellen) staat als data bovenaan het script: `LANES`, `EXPERIENCE`, `WISHES`, `LOGIN_MATRIX`. |
| `eherkenning.html` | Achtergrondpagina eHerkenning, met links naar: |
| `eherkenning-dienstencatalogus.html` | Deel 1: de dienstencatalogus, de kaart bij deel 4, 5 en 6. Open vraag 1. |
| `eherkenning-aansluiten.html` | Deel 2: een dienstverlener sluit een dienst aan op eHerkenning (bestaande flow, met het landschap). |
| `eherkenning-machtigen.html` | Deel 3: Karin neemt eHerkenning af en machtigt Bilal (bestaande flow). |
| `eherkenning-inloggen.html` | Deel 4: Bilal logt in bij een losse dienst, zonder dienstbemiddelaar (bestaande flow). Open vraag 2. |
| `dienstbemiddeling-statisch.html` | Deel 5: statische dienstbemiddeling, één vaste dienst van één dienstaanbieder (status onbekend, voorbeeld Loket VOG en Justis). Open vraag 3 en 4. |
| `dienstbemiddeling-dynamisch.html` | Deel 6: dynamische dienstbemiddeling, diensten van meerdere dienstaanbieders via een portaal met SSO (status onbekend, voorbeeld MOZa-portaal). Open vraag 3 en 4 komen hier terug. |
| `ebw.html` | Achtergrondpagina EBW, met links naar: |
| `european-business-wallet-landschap.html` | Schema EBW-landschap en vier presentaties (openbaar). |
| `webuild.html` | Analyses van WE BUILD-use cases BU3, BU4 en BU6 (op basis van D2.1 en D4.1). |
| `begrippen.js` | Uitleg bij afkortingen en begrippen op alle pagina's, ook in schema's (stippellijn, uitleg bij aanwijzen). Elk begrip wordt één keer per pagina gemarkeerd; een paneel telt als eigen context. Nieuw begrip: toevoegen aan `BEGRIPPEN`. |
| `opmerkingen.js` | Opmerkingen op de pagina's naast de roadmap. |
| `stappen-presentatie.js` | Gedeelde presentatie van stappenschema's (zie skill `.claude/skills/stappenpresentatie`). |
| `inloggen.html` | Sjabloon voor de pagina "Inloggen". |
| `server.py` | Levert de site, het inloggen via Keycloak en de API voor opmerkingen. |
| `avatars/` | Avatars van de persona's Karin Jansen, Bilal Yılmaz en Yassin Amrani (van cx-moza.rijksapp.dev). |
| `schermen/` | Schermafbeeldingen van de inlogroute bij UWV (nagelopen op 20 oktober 2026). |
| `logos/` | Officiële logo's (licht en donker). |
| `vendor/nldd/` | NLDD design system 0.8.99 (script, CSS, lettertypen), lokaal meegeleverd. |
| `build.py` | Bouwt zelfstandige pagina's in `dist/` met alles ingebed. |

De pagina's zijn gebouwd met het [NLDD design system](https://minbzk.github.io/storybook/). Eigen CSS is beperkt tot één gemarkeerd blok voor de roadmaptabel (bevroren kolom en kopregel, jaarlijnen, afhankelijkheidslijnen, stippelrand).

## Wijzigen

1. Pas `index.html` of `eherkenning.html` aan.
2. Bekijk het lokaal:

   ```bash
   python3 -m http.server 8905
   ```

   en open http://localhost:8905.
3. Maak een branch en open een pull request naar `main` (beheerders kunnen direct pushen).
4. GitHub Actions bouwt de site bij de pull request als controle (check `build`); die moet slagen voordat je kunt mergen.
5. Na de merge bouwt GitHub Actions het image en rolt het uit naar ZAD.

Een zelfstandige versie (bijvoorbeeld om te mailen of elders te publiceren) maak je met `python3 build.py`; het resultaat staat in `dist/`.

## Opmerkingen

Opmerkingen staan op de site zelf. Je bent ingelogd met je rijksaccount (SSO Rijk); je naam komt daaruit.

Dat werkt op alle pagina's. De roadmap (`index.html`) heeft een eigen variant met opmerkingen bij de punten in de verdieping en een opmerkingenarchief; de andere pagina's gebruiken `opmerkingen.js` (Option/Alt + klik, oranje markeringen en de knop *Opmerkingen op deze pagina* in de footer). Opmerkingen op een andere pagina dan de roadmap hebben een anker dat begint met `pagina:<bestand>|`.

- **Plaatsen:** Option (Mac) of Alt + klik ergens op de pagina, of de tekstballon bij een punt in de verdieping. Een opmerking bij een punt staat in de verdieping onder dat punt; een opmerking op een plek verschijnt als oranje markering. Tegels met open opmerkingen tonen een teller.
- **Reageren:** knop *Reageren* bij een draadje.
- **Oplossen** (editors): knop *Oplossen* met een conclusie; *Heropenen* kan altijd. Met *Verwijderen* haalt een editor een opmerking met alle reacties definitief weg (na bevestiging). Wie editor is, regelt de omgevingsvariabele `EDITORS` (komma-gescheiden e-mailadressen; leeg = iedereen).
- **Via Claude:** Claude kan opmerkingen oplossen via het browserpaneel, nadat je daar met SSO Rijk bent ingelogd.

## Techniek

- `server.py` levert de site en de API (`/api/ik`, `/api/opmerkingen`, `/api/opmerkingen/<id>/reacties|oplossen|heropenen|verwijderen`). Alleen de standaardbibliotheek; opslag in SQLite op het persistent volume `/data`.
- De identiteit komt uit de headers van de authorization-wall (oauth2-proxy met SSO Rijk). De app is alleen via die proxy bereikbaar.
- `Containerfile` bouwt de zelfstandige pagina's en de server in één image. De workflow bouwt het image bij elke push op `main` en rolt het uit naar ZAD (secret `ZAD_API_KEY`).
- Lokaal met opmerkingen:

  ```bash
  SITE_DIR=. DATA_DIR=.data DEV_USER=voornaam.achternaam@rijksoverheid.nl PORT=8906 python3 server.py
  ```

## Licentie

EUPL-1.2. Logo's van DigiD, eHerkenning, de EU Digital Identity Wallet en de European Business Wallet zijn eigendom van hun beheerders en vallen niet onder deze licentie.
