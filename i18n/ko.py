# Korean translation of the WoollyDesk website: only the full farmer's guide (layout.GUIDE_LANGS).
#
# The guide body is translated as a whole in the game repo (landing/guide/ko-body.html).
# Here are only its <title> and description, and the Korean fonts.
#
# The app is in Korean too, so the names of its menus, buttons and settings are the app's own Korean names
# (Resources/ko.lproj/Localizable.strings in the game repo). The glossary and the style rules are in the game repo:
# docs/localization/ko-style.md. 해요체 in sentences, macOS words as macOS Korean writes them (데스크탑, 메뉴 막대).

# Words that may stay in English on the Korean pages.
KEEP_ENGLISH = """
WoollyDesk Woolly Desk Mac macOS App Store Apple silicon Intel Finder Dock Sonoma WeatherKit Stage Manager GitHub Pages Google Fonts
IP cookie txt English Firebase Analytics Crashlytics Umami Windows Cloudflare Notion Worker CPU nbsp NEW All rights reserved
""".split()

COMMON = [
    # Grandstander, Nunito and Caveat have no Korean letters: the Korean pages also load Jua (round, for titles),
    # Gowun Dodum (soft, for text) and Gamja Flower (handwritten notes); see site.css
    ("family=Grandstander:wght@500;700;800&family=Nunito",
     "family=Grandstander:wght@500;700;800&family=Jua&family=Gowun+Dodum&family=Gamja+Flower&family=Nunito"),
]

PAGES = {
    # the full farmer's guide (private, in the game repo; see scripts/layout.py)
    "private": [
        ("<title>WoollyDesk Farmer's Guide</title>", "<title>WoollyDesk — 농부 가이드</title>"),
        ('content="How to play WoollyDesk: the menu bar, desktop buttons, sheep care, shearing, the shop and unlocks, tools, buildings, seasons and all settings."',
         'content="WoollyDesk 즐기는 법: 메뉴 막대, 데스크탑 버튼, 양 돌보기, 털 깎기, 상점과 잠금 해제, 도구, 건물, 계절, 모든 설정."'),
    ],
}
