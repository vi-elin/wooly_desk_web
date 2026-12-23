#!/usr/bin/env python3
"""Build the translated sites (uk/, ja/) from the English pages and i18n/<lang>.py.

    python3 scripts/layout.py    # first, if the header or footer changed
    python3 scripts/i18n.py      # writes uk/*.html and ja/*.html

How it works
- The English page is the only source of layout and code. The script copies it, puts in the Ukrainian
  <head> block, header and footer (scripts/layout.py with lang="uk"), and then replaces every English phrase
  listed in i18n/uk.py with its Ukrainian translation.
- It stops with an error when an English phrase from i18n/uk.py is no longer on the page (the English text
  changed: update the translation), and it lists English words that are still on a Ukrainian page
  (new English text without a translation).
- Long text pages are translated as a whole: i18n/uk/<page> holds the Ukrainian page body (everything between
  <!--/HEADER--> and <!--FOOTER-->), i18n/ja/<page> the Japanese one. Its first line stores a fingerprint of the
  English body it was translated from. When the English body changes, the script says so; update the
  translation, then run
      python3 scripts/i18n.py --stamp guide.html        # Ukrainian
      python3 scripts/i18n.py --stamp ja guide.html     # another language
  to save the new fingerprint.
- Links to pictures, site.css, site.js and sound.js get "../" because the translated pages live one folder deeper.
"""
import hashlib, importlib.util, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import layout  # noqa: E402

LANGS = [code for code in layout.LANGS if code != "en"]
# guide-only languages (layout.GUIDE_LANGS): only the private farmer's guide, no public pages
GUIDE_LANGS = list(layout.GUIDE_LANGS)


def module(lang: str):
    """i18n/<lang>.py: KEEP_ENGLISH, COMMON and PAGES of one language."""
    spec = importlib.util.spec_from_file_location(lang, ROOT / "i18n" / f"{lang}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def visible_english(html: str, allowed: set[str]) -> list[str]:
    """English words a visitor could read on the page (text, alt, aria-label, title, placeholder)."""
    html = re.sub(r'<meta name="viewport"[^>]*>', " ", html)
    attrs = " ".join(m.group(2) for m in re.finditer(r'\b(alt|aria-label|title|placeholder)="([^"]*)"', html))
    # the app is translated too, so its names must be in the page's language (no exception for <b>)
    html = re.sub(r"[\w.+-]+@[\w.-]+", " ", html)
    html = re.sub(r'<a [^>]*hreflang="en"[^>]*>.*?</a>', " ", html, flags=re.S)   # the "English" switch
    html = re.sub(r'<span class="lang-item on"[^>]*>.*?</span>', " ", html, flags=re.S)
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<code>.*?</code>|<kbd>.*?</kbd>", " ", html, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    words = re.findall(r"[A-Za-z][A-Za-z'’-]{2,}", body + " " + attrs)
    return sorted({w for w in words if w not in allowed and w.lower() not in allowed})


BODY = re.compile(r"(<!--/HEADER-->)(.*?)(<!--FOOTER-->)", re.S)
STAMP = re.compile(r"^<!-- en-sha256: ([0-9a-f]{64}) -->\n")


def en_body(html: str) -> str:
    return BODY.search(html).group(2)


def fingerprint(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def sources(page: str, lang: str) -> tuple[pathlib.Path, pathlib.Path]:
    """The English page and the file with its translated body. The private guide keeps both in the game repo."""
    if layout.is_private(page):
        return layout.PRIVATE / page, layout.PRIVATE / f"{lang}-body.html"
    return ROOT / page, ROOT / "i18n" / lang / page


def build(page: str, lang: str) -> tuple[str, list[str], list[str]]:
    tr_mod = module(lang)
    src, body_file = sources(page, lang)
    en = src.read_text()
    t = layout.apply(en, page, lang)
    stale = []
    if body_file.exists():
        tr = body_file.read_text()
        m = STAMP.match(tr)
        if not m or m.group(1) != fingerprint(en_body(en)):
            stale.append(f"the English body of {page} changed since it was translated ({body_file.name})")
        new_body = STAMP.sub("", tr, count=1)
        t = BODY.sub(lambda mm: mm.group(1) + new_body + mm.group(3), t, count=1)
    assert '<html lang="en">' in t, f"{page}: missing <html lang=\"en\">"
    t = t.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    pairs = list(tr_mod.COMMON) + list(tr_mod.PAGES.get("private" if layout.is_private(page) else page, []))
    missing = list(stale)
    for src, dst in sorted(pairs, key=lambda p: -len(p[0])):
        n = t.count(src)
        if n == 0:
            if (src, dst) not in tr_mod.COMMON:
                missing.append(src)
            continue
        t = t.replace(src, dst)
    # the translated pages are one folder deeper
    t = (t.replace('href="site.css', 'href="../site.css').replace('src="site.js', 'src="../site.js').replace('src="sound.js', 'src="../sound.js')
          .replace('src="assets/', 'src="../assets/').replace('srcset="assets/', 'srcset="../assets/').replace('data-src-m="assets/', 'data-src-m="../assets/').replace('url("assets/', 'url("../assets/')
          .replace("`assets/${n}.webp`", "`../assets/${n}.webp`").replace("`assets/${n}.png`", "`../assets/${n}.png`"))
    assert 'src="assets/' not in t and 'url("assets/' not in t and '`assets/' not in t, f"{page}: a picture link was not moved"
    t = layout.clean_links(t)   # the translated body comes in after layout.apply
    t = layout.social(t, page, lang)   # the preview tags take the translated title and description
    return t, missing, visible_english(t, set(tr_mod.KEEP_ENGLISH))


def stamp(page: str, lang: str) -> None:
    """--stamp private stamps the private farmer's guide."""
    if page == "private":
        page = layout.private_pages()[0]
    src, f = sources(page, lang)
    tr = STAMP.sub("", f.read_text(), count=1)
    f.write_text(f"<!-- en-sha256: {fingerprint(en_body(src.read_text()))} -->\n" + tr)
    print(f"stamped {f.name} for {page} ({lang})")


def redirect(lang: str) -> str:
    """faq.html: the old FAQ address sends visitors to "questions"."""
    return (ROOT / "faq.html").read_text().replace('<html lang="en">', f'<html lang="{lang}">', 1).replace(
        'href="https://woollydesk.com/questions"', f'href="https://woollydesk.com/{lang}/questions"', 1)


def main() -> int:
    if len(sys.argv) > 2 and sys.argv[1] == "--stamp":
        args = sys.argv[2:]
        lang = args.pop(0) if args[0] in LANGS + GUIDE_LANGS else "uk"
        for page in args:
            stamp(page, lang)
        return 0
    problems = 0
    for lang in LANGS + GUIDE_LANGS:
        public = lang in LANGS
        out = ROOT / lang
        if public:
            out.mkdir(exist_ok=True)
            (out / "faq.html").write_text(redirect(lang))
        for page in (layout.PAGES if public else []):
            t, missing, left = build(page, lang)
            save(out / page, t, f"{lang}/{page}", missing)
            report(page, missing, left)
            problems += len(missing)
        for page in layout.private_pages():
            if not sources(page, lang)[1].exists():
                print(f"{lang}/{page} (private): skipped, no {lang}-body.html in the game repo")
                continue
            t, missing, left = build(page, lang)
            (layout.PRIVATE / lang).mkdir(exist_ok=True)
            save(layout.PRIVATE / lang / page, t, f"{lang}/{page} (private)", missing)
            report(page, missing, left)
            problems += len(missing)
    if problems:
        print(f"\n{problems} translation(s) need an update in i18n/<lang>.py or i18n/<lang>/")
    return 1 if problems else 0


def save(path: pathlib.Path, text: str, name: str, missing: list[str]) -> None:
    """Writes a built page. A page whose translated body is older than the English one is NOT written:
    the old text must never replace a newer page (this happened to the privacy policy)."""
    if any(m.startswith("the English body") for m in missing):
        print(f"{name}: NOT written, its translation is out of date")
        return
    path.write_text(text)
    print(f"{name}: written")


def report(page: str, missing: list[str], left: list[str]) -> None:
    for m in missing:
        print(f"  ✗ {m[:110]}" if m.startswith("the English body") else f"  ✗ English text not found (it changed?): {m[:90]!r}")
    if left:
        print(f"  ! English words left on the page: {', '.join(left)}")


if __name__ == "__main__":
    sys.exit(main())
