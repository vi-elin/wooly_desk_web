# WoollyDesk — website

The landing page for **WoollyDesk**, a cozy sheep farm that lives on your Mac or Windows desktop.

## Run locally

The pictures live in the private game repo, not here. Copy them first:

```bash
./scripts/sync-assets.sh
python3 -m http.server 8791
```

Then open http://localhost:8791.

## Files

- `index.html` — the home page (its own CSS and JS are inside the file).
- `guide.html`, `questions.html`, `support.html`, `privacy.html` — the other pages.
- `site.css`, `site.js` — shared styles and behaviour: the floating header, the footer, the guide contents, the FAQ search.
- `sound.js`, `sounds/` — farm sounds on the home page (rain, crickets, wind, birds, sheep) and the sound switch in the header. The sheep voice is a CC0 recording (`sounds/CREDITS.txt`); the other sounds are made in the browser, with the same formulas as the game.
- `scripts/layout.py` — writes the shared header and footer into every page. Edit the header or footer there, then run `python3 scripts/layout.py`.
- `brand/` — the logo: `logo.svg` (header and footer), `favicon.svg`, `favicon-32.png` and `apple-touch-icon.png`. The deploy copies this folder as it is.
- `assets/` — not in git. The deploy workflow copies `landing/assets` from the private repo `vi-elin/woolly_desk`.
- `.github/workflows/pages.yml` — builds the page with the pictures and publishes it to GitHub Pages.

## Store link

The Mac buttons link to the Mac App Store: https://apps.apple.com/us/app/woollydesk/id6835623511.
The address is in `STORE_URL` in `scripts/layout.py` (header and menu) and near the top of the script in `index.html` (hero and final buttons).
The Windows buttons link to the Microsoft Store: https://apps.microsoft.com/detail/9nftsjcnkpp3?ocid=webpdpshare.
The address is in `WIN_STORE_URL` in `scripts/layout.py` (header and menu), in `index.html` (hero and final buttons) and in the FAQ of every language
(`questions.html`, `i18n/<lang>/questions.html`). The header has one button in two halves: Mac and Windows.
The Mac and Windows waitlists are closed. The button "Want it on a phone or tablet?" (`data-mobile-ask`: home page, menu, FAQ) opens a request form
(`site.js`), and the Worker in `worker/` writes each request to Notion.

## Ukrainian and Japanese versions

The Ukrainian site is in `uk/` (https://woollydesk.com/uk/), the Japanese site in `ja/` (https://woollydesk.com/ja/),
the Korean site in `ko/` and the Traditional Chinese (Taiwan) site in `zh-Hant/`.
Do not edit `uk/*.html` or `ja/*.html` by hand: they are built.

- `i18n/uk.py`, `i18n/ja.py` — phrase pairs (English → translation) for the home page and the page titles.
- `i18n/uk/*.html`, `i18n/ja/*.html` — whole translated bodies of the guide, FAQ, support and privacy pages.
- `scripts/i18n.py` — builds `uk/` and `ja/` from the English pages and the translations.
- `scripts/layout.py` — `LANGS` lists the languages; the header menu and the footer link to every one of them.

After you change an English page:

```bash
python3 scripts/layout.py   # if the header or footer changed
python3 scripts/i18n.py     # rebuilds uk/, ja/, ko/ and zh-Hant/ and lists what needs a new translation
```

If the English body of a page changed, the script does not write the translated page, so an old text cannot replace a newer one.
In that case, update `i18n/<lang>/<page>`, then save the new fingerprint:

```bash
python3 scripts/i18n.py --stamp guide.html      # Ukrainian
python3 scripts/i18n.py --stamp ja guide.html   # Japanese
```

The app is translated too, so the pages use the app's own names of menus, buttons and settings in each language
(`Resources/<lang>.lproj/Localizable.strings` in the game repo). The Japanese words and style rules are in the game repo,
`docs/localization/ja-style.md`. The Japanese pages load Zen Maru Gothic and Klee One (see `site.css`).

The private farmer's guide has a Ukrainian version only (`landing/guide/uk-body.html` in the game repo). A Japanese one
needs `landing/guide/ja-body.html`; the build and the deploy pick it up when it exists.
