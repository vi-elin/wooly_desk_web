#!/usr/bin/env python3
"""Write the shared header, footer and <head> boot block into every English page.

Each page has the markers <!--BOOT--> … <!--/BOOT-->, <!--HEADER--> … <!--/HEADER--> and
<!--FOOTER--> … <!--/FOOTER-->. Edit them here, then run:

    python3 scripts/layout.py      # English pages
    python3 scripts/i18n.py        # the other languages in uk/ and ja/ (the same functions with lang="uk" or "ja")
"""
import hashlib, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://woollydesk.com"
STORE_URL = "https://apps.apple.com/us/app/woollydesk/id6835623511"
WIN_STORE_URL = "https://apps.microsoft.com/detail/9nftsjcnkpp3?ocid=webpdpshare"
PAGES = ["index.html", "guide.html", "questions.html", "support.html", "privacy.html"]

# The full farmer's guide is for players only. Its source lives in the private game repo (landing/guide/),
# under a page name nobody can guess. The app opens it from Settings. The deploy copies it next to the
# public pages. It has no links from the site, and search engines are asked not to list it.
import os
PRIVATE = pathlib.Path(os.environ.get("WD_GAME", ROOT.parent / "Sheep Farm")) / "landing" / "guide"


def private_pages() -> list[str]:
    return sorted(p.name for p in PRIVATE.glob("farmer-guide-*.html")) if PRIVATE.is_dir() else []


def is_private(page: str) -> bool:
    return page.startswith("farmer-guide-")


def langs_for(page: str) -> list[str]:
    """The languages a page has. The private guide has only the languages with a body in the game repo."""
    if not is_private(page):
        return LANGS
    return [code for code in LANGS + GUIDE_LANGS if code == "en" or (PRIVATE / f"{code}-body.html").exists()]
LANGS = ["en", "uk", "ja", "ko", "zh-Hant"]   # zh-Hant: Traditional Chinese, for Taiwan
# Languages that have only the full farmer's guide (in <lang>/), not the public pages.
# Their header and footer link to the English public pages. None at the moment.
GUIDE_LANGS: list[str] = []

T = {
    "en": {
        "sections": {"#watch": "Watch", "#flock": "The flock", "#seasons": "Seasons", "#tidy": "Tidy up",
                     "#village": "Build", "#holidays": "Holidays"},
        "pages": {"index.html": "Home", "guide.html": "Guide", "questions.html": "FAQ", "support.html": "Support"},
        "get": "Get for Mac", "on_page": "On this page", "pages_label": "Pages", "menu": "Menu", "main": "Main",
        "home_label": "WoollyDesk home", "switch": "УКР", "switch_label": "Українською", "lang": "Language", "get_win": "Get for Windows", "ask": "Want it on a phone or tablet?",
        "about": "A cozy sheep farm that lives on your Mac or Windows desktop, behind every window.",
        "learn": "Learn", "help": "Help", "legal": "Legal", "shop": "The shop", "settings": "Settings",
        "privacy": "Privacy policy", "copy": "© 2026 WoollyDesk. All rights reserved.",
        "sale": "Winter sale", "sale_until": "through Dec 16",
        "sale_days": {"last": "last day!", "other": "{n} days left"},
    },
    "uk": {
        "sections": {"#watch": "Наживо", "#flock": "Отара", "#seasons": "Сезони", "#tidy": "Прибирання",
                     "#village": "Будівлі", "#holidays": "Свята"},
        "pages": {"index.html": "Головна", "guide.html": "Посібник", "questions.html": "Питання", "support.html": "Підтримка"},
        "get": "Завантажити для Mac", "on_page": "На цій сторінці", "pages_label": "Сторінки", "menu": "Меню", "main": "Головне меню",
        "home_label": "WoollyDesk, головна", "switch": "EN", "switch_label": "English", "lang": "Мова", "get_win": "Завантажити для Windows", "ask": "Хочете на телефон чи планшет?",
        "about": "Затишна ферма з вівцями, яка живе на робочому столі вашого Mac або ПК з Windows, за всіма вікнами.",
        "learn": "Дізнатися", "help": "Допомога", "legal": "Правове", "shop": "Магазин", "settings": "Налаштування",
        "privacy": "Політика конфіденційності", "copy": "© 2026 WoollyDesk. Усі права захищено.",
        "sale": "Зимова знижка", "sale_until": "до 16 грудня включно",
        "sale_days": {"last": "останній день!", "one": "ще {n} день", "few": "ще {n} дні", "many": "ще {n} днів", "other": "ще {n} дня"},
    },
    "ja": {
        "sections": {"#watch": "ライブ", "#flock": "羊たち", "#seasons": "季節", "#tidy": "おそうじ",
                     "#village": "建物", "#holidays": "ホリデー"},
        "pages": {"index.html": "ホーム", "guide.html": "ガイド", "questions.html": "よくある質問", "support.html": "サポート"},
        "get": "Mac 版を入手", "on_page": "このページ", "pages_label": "ページ", "menu": "メニュー", "main": "メインメニュー",
        "home_label": "WoollyDesk ホーム", "switch": "JA", "switch_label": "日本語", "lang": "言語", "get_win": "Windows 版を入手", "ask": "スマホ・タブレット版をリクエスト",
        "about": "Mac と Windows のデスクトップ、すべてのウインドウの後ろで暮らす、のんびりした羊の農場。",
        "learn": "使いかた", "help": "ヘルプ", "legal": "法的情報", "shop": "ショップ", "settings": "設定",
        "privacy": "プライバシーポリシー", "copy": "© 2026 WoollyDesk. 無断転載・複製を禁じます。",
        "sale": "冬のセール", "sale_until": "12月16日まで",
        "sale_days": {"last": "本日が最終日！", "other": "残り{n}日"},
    },
    "ko": {
        "sections": {"#watch": "라이브", "#flock": "양들", "#seasons": "계절", "#tidy": "청소",
                     "#village": "건물", "#holidays": "홀리데이"},
        "pages": {"index.html": "홈", "guide.html": "가이드", "questions.html": "자주 묻는 질문", "support.html": "문의하기"},
        "get": "Mac용 받기", "on_page": "이 페이지에서", "pages_label": "페이지", "menu": "메뉴", "main": "주 메뉴",
        "home_label": "WoollyDesk 홈", "switch": "KO", "switch_label": "한국어", "lang": "언어", "get_win": "Windows용 받기", "ask": "휴대폰·태블릿 버전 요청하기",
        "about": "Mac과 Windows 데스크탑, 모든 윈도우 뒤에서 살아가는 포근한 양 농장.",
        "learn": "알아보기", "help": "도움말", "legal": "법적 고지", "shop": "상점", "settings": "설정",
        "privacy": "개인정보 처리방침", "copy": "© 2026 WoollyDesk. 모든 권리 보유.",
        "sale": "겨울 세일", "sale_until": "12월 16일까지",
        "sale_days": {"last": "오늘이 마지막 날!", "other": "{n}일 남음"},
    },
    # Traditional Chinese (Taiwan): the words follow docs/localization/zh-Hant-style.md in the game repo.
    "zh-Hant": {
        "sections": {"#watch": "即時畫面", "#flock": "羊群", "#seasons": "季節", "#tidy": "打掃",
                     "#village": "建造", "#holidays": "節慶"},
        "pages": {"index.html": "首頁", "guide.html": "指南", "questions.html": "常見問題", "support.html": "支援"},
        "get": "下載 Mac 版", "on_page": "本頁內容", "pages_label": "頁面", "menu": "選單", "main": "主選單",
        "home_label": "WoollyDesk 首頁", "switch": "繁中", "switch_label": "繁體中文", "lang": "語言", "get_win": "下載 Windows 版", "ask": "想要手機或平板版？告訴我們",
        "about": "一座溫馨的綿羊農場，就住在你的 Mac 或 Windows 桌面上、所有視窗的後方。",
        "learn": "認識農場", "help": "協助", "legal": "法律資訊", "shop": "商店", "settings": "設定",
        "privacy": "隱私權政策", "copy": "© 2026 WoollyDesk。保留所有權利。",
        "sale": "冬季特賣", "sale_until": "至 12 月 16 日",
        "sale_days": {"last": "最後一天！", "other": "還剩 {n} 天"},
    },
}

SECTION_ICONS = {"#watch": "cloud_0", "#flock": "sheep_cream_idle", "#seasons": "decor_tree_autumn",
                 "#tidy": "broom", "#village": "house_pinkCottage_summer", "#holidays": "holiday_christmasTree"}
PAGES_NAV = ["guide.html", "questions.html", "support.html"]
SHEET_ICONS = {"index.html": "sheep_white_happy", "guide.html": "house_barn_summer",
               "questions.html": "sheep_lamb_happy", "support.html": "house_logCabin_summer"}

LANG_NAMES = {"en": "English", "uk": "Українська", "ja": "日本語", "ko": "한국어", "zh-Hant": "繁體中文"}
# the footer link to a language, in that language
FOOT_NAMES = {"en": "English", "uk": "Українською", "ja": "日本語", "ko": "한국어", "zh-Hant": "繁體中文"}
GLOBE = ('<svg class="globe" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/>'
         '<path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9s1.2-6.4 3.8-9Z" fill="none" stroke="currentColor" stroke-width="2"/></svg>')
CARET = '<svg class="caret" viewBox="0 0 12 8" aria-hidden="true"><path d="M1.5 1.5 6 6l4.5-4.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg class="check" viewBox="0 0 16 12" aria-hidden="true"><path d="M1.5 6.5 6 10.5 14.5 1.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def lang_items(page: str, lang: str, cls: str) -> str:
    """All languages: the current one is marked, the others link to the same page."""
    out = []
    for code in langs_for(page):
        name = LANG_NAMES[code]
        if code == lang:
            out.append(f'<span class="{cls} on" role="menuitemradio" aria-checked="true" lang="{code}">{CHECK}{name}</span>')
        else:
            out.append(f'<a class="{cls}" role="menuitemradio" aria-checked="false" href="{other(page, lang, code)}" hreflang="{code}" lang="{code}">{CHECK}{name}</a>')
    return "".join(out)


WIN_ICON = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M2 4.2 8.6 3.3v6.2H2Zm7.6-1 8.4-1.2v7.5H9.6ZM2 10.5h6.6v6.2L2 15.8Zm7.6 0H18V18l-8.4-1.2Z" fill="currentColor"/></svg>')

# a tablet and a phone: the request for other platforms (site.js opens its form)
ASK_ICON = ('<svg viewBox="0 0 24 20" aria-hidden="true"><path d="M3 1h10a2 2 0 0 1 2 2v2.2h-2V3.6H3v11h7V18H3a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2Zm11.6 6h5.8A1.6 1.6 0 0 1 22 8.6v8.8a1.6 1.6 0 0 1-1.6 1.6h-5.8a1.6 1.6 0 0 1-1.6-1.6V8.6A1.6 1.6 0 0 1 14.6 7Zm.4 2v7h5V9Z" fill="currentColor" fill-rule="evenodd"/></svg>')

CLOUD = ('<svg viewBox="0 0 30 24" aria-hidden="true"><circle cx="9" cy="8" r="4.6" fill="#F6CF6A" stroke="#3A2F2A" stroke-width="1.8"/>'
         '<path d="M8 20.5h15a4.3 4.3 0 0 0 .4-8.6 6 6 0 0 0-11.5 1.2A3.7 3.7 0 0 0 8 20.5Z" fill="#FBF8F1" stroke="#3A2F2A" stroke-width="1.8"/></svg>')


def url(page: str, lang: str) -> str:
    """Public address of a page in a language. Addresses have no ".html": GitHub Pages finds the file by itself."""
    path = "" if page == "index.html" else page.removesuffix(".html")
    return f"{SITE}/{path}" if lang == "en" else f"{SITE}/{lang}/{path}"


def other(page: str, lang: str, to: str) -> str:
    """Relative link from a page in one language to the same page in another language.
    English pages are at the top, the other languages one folder deeper (uk/, ja/)."""
    up = "" if lang == "en" else "../"
    return f"{up}{page}" if to == "en" else f"{up}{to}/{page}"


# The winter sale: 50% off. December 16 is the last sale day; on December 17 the new price starts.
# site.js counts the days left and removes the sign from December 17. After the sale, set SALE = False and run the scripts.
SALE = False
SALE_END = "2026-12-17"   # the first day at the full price


# The sign's pictures: a red gift bow on the ribbon, a Santa hat for the sheep, a small gold star.
SALE_BOW = ('<svg class="bow" viewBox="0 0 80 68" aria-hidden="true"><g stroke="#3A2F2A" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round">'
            '<path d="M36.5 47C33 52 27 56 20 59L25.5 60.5 23 65C31 61 37 55 40.5 49Z" fill="#A92F27"/>'
            '<path d="M43.5 47C47 52 53 56 60 59L54.5 60.5 57 65C49 61 43 55 39.5 49Z" fill="#A92F27"/>'
            '<path d="M37 41C33 33 27 22 18 18 10 15 4 21 5 29 6 38 16 45 26 47 31 48 34 48 37 48Z" fill="#D2443A"/>'
            '<path d="M43 41C47 33 53 22 62 18 70 15 76 21 75 29 74 38 64 45 54 47 49 48 46 48 43 48Z" fill="#D2443A"/>'
            '<path d="M33.5 42C30 36 24 28 18 26 13 25 11 29 13 33 16 38 25 42 33.5 44.5Z" fill="#8E2721" stroke-width="1.8"/>'
            '<path d="M46.5 42C50 36 56 28 62 26 67 25 69 29 67 33 64 38 55 42 46.5 44.5Z" fill="#8E2721" stroke-width="1.8"/>'
            '<rect x="34.5" y="39" width="11" height="12" rx="4" fill="#C93C32"/></g>'
            '<path d="M9 23C12 20 17 20 21 22M71 23C68 20 63 20 59 22M37.5 43Q40 41.5 42.5 43" stroke="#F4A296" stroke-width="2" fill="none" stroke-linecap="round"/></svg>')
SALE_HAT = ('<svg viewBox="0 0 40 34" aria-hidden="true"><path d="M3 28C8 14 18 3 33 6 30 12 31 18 34 24Z" fill="#D2443A" stroke="#3A2F2A" stroke-width="2.2" stroke-linejoin="round"/>'
            '<circle cx="34" cy="6" r="4.5" fill="#fff" stroke="#3A2F2A" stroke-width="2"/><rect x="0" y="24" width="38" height="8" rx="4" fill="#fff" stroke="#3A2F2A" stroke-width="2.2"/></svg>')
SALE_STAR = '<svg class="tw" viewBox="0 0 10 10" aria-hidden="true"><path d="M5 0L6 4 10 5 6 6 5 10 4 6 0 5 4 4Z"/></svg>'


def sale_sign(page: str, lang: str) -> str:
    """A night-blue sign that hangs under the header, wrapped like a gift: a red ribbon and bow, a sheep in a Santa hat
    on top, the sale and the days left. Not on the players' private guide."""
    if not SALE or is_private(page):
        return ""
    t = T[lang]
    days = json.dumps(t["sale_days"], ensure_ascii=False).replace('"', "&quot;")
    return (f'\n<div class="sale-sign" data-sale-end="{SALE_END}">'
            '<svg class="ropes" viewBox="0 0 180 44" aria-hidden="true"><path d="M30 0 V44 M150 0 V44" stroke-linecap="round"/></svg>'
            f'<a class="board" href="{STORE_URL}" target="_blank" rel="noopener" data-umami-event="mac-store-open-sale">'
            f'<span class="ribbon" aria-hidden="true"></span>{SALE_BOW}'
            f'<span class="sheep" aria-hidden="true"><img src="assets/sheep_white_happy.webp" alt="">{SALE_HAT}</span>'
            f'<span class="what">{t["sale"]} <span class="pct">−50%</span></span>'
            f'<span class="days" data-days="{days}">{t["sale_until"]}</span>{SALE_STAR * 3}</a></div>')


def pub(href: str, lang: str) -> str:
    """A link to a public page. A guide-only language has no public pages: it links to the English page."""
    return "../" + href if lang in GUIDE_LANGS and not href.startswith("#") else href


def header(page: str, lang: str = "en") -> str:
    t = T[lang]
    home = page == "index.html"
    links = []
    if home:
        links += [f'<a href="{h}">{n}</a>' for h, n in t["sections"].items()]
    else:
        links.append(f'<a href="{pub("index.html", lang)}">{t["pages"]["index.html"]}</a>')
    links.append('<span class="sep" aria-hidden="true"></span>')
    # the full farmer's guide does not link to the short public guide: it already holds all of it
    nav = [h for h in PAGES_NAV if not (is_private(page) and h == "guide.html")]
    for h in nav:
        cur = ' aria-current="page"' if h == page else ""
        links.append(f'<a href="{pub(h, lang)}"{cur}>{t["pages"][h]}</a>')

    sheet = []
    if home:
        sheet.append(f'<span class="sheet-label">{t["on_page"]}</span>')
        sheet += [f'<a href="{h}"><img src="assets/{SECTION_ICONS[h]}.webp" alt="">{n}</a>' for h, n in t["sections"].items()]
        sheet.append(f'<span class="sheet-label">{t["pages_label"]}</span>')
    else:
        sheet.append(f'<span class="sheet-label">{t["pages_label"]}</span>')
        sheet.append(f'<a href="{pub("index.html", lang)}"><img src="assets/{SHEET_ICONS["index.html"]}.webp" alt="">{t["pages"]["index.html"]}</a>')
    for h in nav:
        cur = ' aria-current="page"' if h == page else ""
        sheet.append(f'<a href="{pub(h, lang)}"{cur}><img src="assets/{SHEET_ICONS[h]}.webp" alt="">{t["pages"][h]}</a>')
    switch = (f'<div class="lang-menu"><button class="lang-switch" type="button" aria-haspopup="true" aria-expanded="false" '
              f'aria-controls="langList" title="{t["lang"]}: {LANG_NAMES[lang]}">{GLOBE}<span class="lang-word">{t["lang"]}</span>{CARET}</button>'
              f'<div class="lang-list" id="langList" role="menu" aria-label="{t["lang"]}">{lang_items(page, lang, "lang-item")}</div></div>')
    brand = "#top" if home else pub("index.html", lang)
    return f"""<!--HEADER-->
<header class="topbar" id="topbar">
  <div class="bar-inner">
    <a class="brand" href="{brand}" aria-label="{t["home_label"]}"><img src="/brand/logo.svg" alt="" width="40" height="40"><span>Woolly<b>Desk</b></span></a>
    <nav class="nav-links" aria-label="{t["main"]}">
      <span class="nav-blob" aria-hidden="true"></span>
      {"".join(links)}
    </nav>
    {switch}
    <div class="bar-cta"><a href="{STORE_URL}" target="_blank" rel="noopener" title="{t["get"]}" aria-label="{t["get"]}" data-umami-event="mac-store-open-header">Mac</a><a href="{WIN_STORE_URL}" target="_blank" rel="noopener" title="{t["get_win"]}" aria-label="{t["get_win"]}" data-umami-event="windows-store-open-header">{WIN_ICON}Windows</a></div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menuSheet" aria-label="{t["menu"]}">{CLOUD}</button>
    <div class="trail" aria-hidden="true"><span class="trail-sheep"><img src="assets/sheep_white_graze0.webp" alt=""></span></div>
  </div>
  <nav class="menu-sheet" id="menuSheet" aria-label="{t["menu"]}">
    {"".join(sheet)}
    <a class="btn sheet-cta" href="{STORE_URL}" target="_blank" rel="noopener" data-umami-event="mac-store-open-menu">{t["get"]}</a>
    <a class="btn sheet-cta win-btn" href="{WIN_STORE_URL}" target="_blank" rel="noopener" data-umami-event="windows-store-open-menu">{WIN_ICON}{t["get_win"]}</a>
    <button class="ask-link sheet-ask" type="button" data-mobile-ask="menu">{ASK_ICON}<span>{t["ask"]}</span></button>
  </nav>
</header>{sale_sign(page, lang)}
<!--/HEADER-->"""


def footer(page: str, lang: str = "en") -> str:
    t_ = T[lang]
    if is_private(page):   # the full guide: its own Settings section, no link to the short public guide
        learn = f'<li><a href="#settings">{t_["settings"]}</a></li>'
    else:
        learn = f'<li><a href="guide.html">{t_["pages"]["guide.html"]}</a></li><li><a href="guide.html#settings">{t_["settings"]}</a></li>'
    t = T[lang]
    hill = "" if page == "index.html" else " hill"
    foot_langs = "".join(f'<li><a class="foot-lang" href="{other(page, lang, code)}" hreflang="{code}" lang="{code}">{FOOT_NAMES[code]}</a></li>'
                         for code in langs_for(page) if code != lang)
    return f"""<!--FOOTER-->
<footer class="site-foot{hill}">
  <div class="foot-stars" aria-hidden="true"></div>
  <div class="wrap" style="position:relative">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="name" href="{pub("index.html", lang)}"><img src="/brand/logo.svg" alt="" width="48" height="48"><span>Woolly<b>Desk</b></span></a>
        <p>{t["about"]}</p>
      </div>
      <div>
        <h4>{t["learn"]}</h4>
        <ul>{learn}<li><a href="{pub("questions.html", lang)}">{t["pages"]["questions.html"]}</a></li></ul>
      </div>
      <div>
        <h4>{t["help"]}</h4>
        <ul><li><a href="{pub("support.html", lang)}">{t["pages"]["support.html"]}</a></li><li><a href="mailto:vielindevelopment@gmail.com">vielindevelopment@gmail.com</a></li></ul>
      </div>
      <div>
        <h4>{t["legal"]}</h4>
        <ul><li><a href="{pub("privacy.html", lang)}">{t["privacy"]}</a></li>{foot_langs}</ul>
      </div>
    </div>
    <div class="foot-base"><span>{t["copy"]}</span></div>
  </div>
</footer>
<!--/FOOTER-->"""


def boot(page: str, lang: str = "en") -> str:
    robots = '<meta name="robots" content="noindex, nofollow">\n' if is_private(page) else ""
    alternates = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{url(page, code)}">' for code in langs_for(page))
    return f"""<!--BOOT-->
{robots}<link rel="icon" href="/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
<link rel="canonical" href="{url(page, lang)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{url(page, "en")}">
<script>try{{var q=new URLSearchParams(location.search);if(q.has("notrack"))localStorage.setItem("umami.disabled","1");else if(q.has("track"))localStorage.removeItem("umami.disabled")}}catch(e){{}}</script>
<script defer src="https://cloud.umami.is/script.js" data-website-id="c4cd17dc-7bdd-45ed-8f7d-eefc8e028185" data-domains="woollydesk.com"></script>
<script>try{{if(sessionStorage.getItem("wd-curtain")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("wd-enter")}}catch(e){{}}</script>
<!--/BOOT-->"""


def fill(text: str, name: str, block: str) -> str:
    full = re.compile(rf"<!--{name}-->.*?<!--/{name}-->", re.S)
    if full.search(text):
        return full.sub(lambda _: block, text, count=1)
    assert f"<!--{name}-->" in text, f"missing <!--{name}--> marker"
    return text.replace(f"<!--{name}-->", block, 1)


def version(name: str) -> str:
    """Short hash of a shared file. A new hash after each change makes browsers load the new file at once."""
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()[:10]


def stamp(text: str) -> str:
    """Add ?v=<hash> to the links to site.css, site.js and sound.js."""
    for name, attr in (("site.css", "href"), ("site.js", "src"), ("sound.js", "src")):
        text = re.sub(rf'{attr}="((?:\.\./)?){re.escape(name)}(?:\?v=\w+)?"', rf'{attr}="\g<1>{name}?v={version(name)}"', text)
    return text


# Links to our own pages, written as "guide.html", "../index.html#get", "uk/questions.html", "https://woollydesk.com/faq.html"…
OWN_LINK = re.compile(r'(href|content)="((?:https://woollydesk\.com/)?(?:\.\./)?(?:(?:uk|ja|ko|zh-Hant)/)?)([a-z0-9-]+)\.html(#[^"]*)?"')


def clean_links(text: str) -> str:
    """Remove ".html" from the links to our own pages: "guide.html" → "guide", "index.html" → "./"."""
    def fix(m: re.Match) -> str:
        attr, base, name, frag = m.group(1), m.group(2), m.group(3), m.group(4) or ""
        if name == "index":
            target = base or "./"
        else:
            target = base + name
        return f'{attr}="{target}{frag}"'
    return OWN_LINK.sub(fix, text)


OG_LOCALE = {"en": "en_US", "uk": "uk_UA", "ja": "ja_JP", "ko": "ko_KR", "zh-Hant": "zh_TW"}
OG_IMAGE = f"{SITE}/assets/farm_day.jpg"


def social(text: str, page: str, lang: str = "en") -> str:
    """Link preview tags (Telegram, Slack, iMessage, Facebook…) from the page's own <title> and description.
    Run it again after a translation: it reads the title and description that are in the text now."""
    esc = lambda v: v.replace("&", "&amp;").replace('"', "&quot;") if "&" not in v else v.replace('"', "&quot;")
    title = re.search(r"<title>(.*?)</title>", text, re.S).group(1).strip()
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    desc = m.group(1) if m else ""
    alt_locales = "\n".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[code]}">' for code in langs_for(page) if code != lang)
    block = f"""<!--OG-->
<meta property="og:type" content="website">
<meta property="og:site_name" content="WoollyDesk">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{alt_locales}
<meta property="og:url" content="{url(page, lang)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="2800">
<meta property="og:image:height" content="1280">
<meta name="twitter:card" content="summary_large_image">
<!--/OG-->"""
    if "<!--OG-->" in text:
        return fill(text, "OG", block)
    return text.replace("<!--/BOOT-->", "<!--/BOOT-->\n" + block, 1)


def apply(text: str, page: str, lang: str = "en") -> str:
    text = stamp(text)
    text = fill(text, "BOOT", boot(page, lang))
    text = social(text, page, lang)
    text = fill(text, "HEADER", header(page, lang))
    return clean_links(fill(text, "FOOTER", footer(page, lang)))


if __name__ == "__main__":
    for p in PAGES:
        path = ROOT / p
        path.write_text(apply(path.read_text(), p, "en"))
        print("updated", p)
    for p in private_pages():
        path = PRIVATE / p
        path.write_text(apply(path.read_text(), p, "en"))
        print("updated (private)", p)
