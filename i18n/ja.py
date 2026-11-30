# Japanese translation of the WoollyDesk website.
#
# PAGES: (English, Japanese) pairs for each page. The English side must match the page exactly.
# Long text pages (guide, FAQ, support, privacy) are translated as a whole in i18n/ja/<page>;
# here they only need their <title> and description.
#
# The app is in Japanese too, so the names of its menus, buttons and settings are the app's own Japanese names
# (Resources/ja.lproj/Localizable.strings in the game repo). The glossary and the style rules are in the game repo:
# docs/localization/ja-style.md. Polite です/ます in sentences, short plain forms on buttons, 「」 for names of
# buttons, menus and settings, full-width punctuation, a space between Japanese and Latin words ("Mac の").

# Words that may stay in English on the Japanese pages.
KEEP_ENGLISH = """
WoollyDesk Woolly Desk Mac macOS App Store Apple silicon Intel Finder Dock Sonoma WeatherKit Stage Manager GitHub Pages Google Fonts
IP cookie txt English Firebase Analytics Crashlytics Umami Windows Cloudflare Notion Worker CPU nbsp NEW
""".split()

COMMON = [
    # Grandstander, Nunito and Caveat have no Japanese letters: the Japanese pages also load Zen Maru Gothic
    # (round and soft, like the game) and Klee One for the handwritten notes (see site.css)
    ("family=Grandstander:wght@500;700;800&family=Nunito",
     "family=Grandstander:wght@500;700;800&family=Zen+Maru+Gothic:wght@500;700&family=Klee+One:wght@600&family=Nunito"),
    # the clock in the hero shows the Japanese day name
    ("d.toLocaleDateString(undefined, { weekday: \"short\" })", "d.toLocaleDateString(\"ja\", { weekday: \"short\" })"),
]

PAGES = {
    "guide.html": [
        ("<title>WoollyDesk Guide</title>", "<title>WoollyDesk — ガイド</title>"),
        ('content="A quick tour of WoollyDesk: where the farm lives, the menu bar, the desktop buttons, the settings and the shortcuts."',
         'content="WoollyDesk のかんたんな案内：農場のある場所、メニューバー、デスクトップのボタン、設定、ショートカット。"'),
    ],
    # the full farmer's guide (private, in the game repo; see scripts/layout.py)
    "private": [
        ("<title>WoollyDesk Farmer's Guide</title>", "<title>WoollyDesk — 農場ガイド</title>"),
        ('content="How to play WoollyDesk: the menu bar, desktop buttons, sheep care, shearing, the shop and unlocks, tools, buildings, seasons and all settings."',
         'content="WoollyDesk の遊びかた：メニューバー、デスクトップのボタン、羊のお世話、毛刈り、ショップと解放、道具、建物、季節、すべての設定。"'),
    ],
    "questions.html": [
        ("<title>WoollyDesk FAQ</title>", "<title>WoollyDesk — よくある質問</title>"),
        ('content="Answers to common questions about WoollyDesk: system needs, performance, privacy, sheep care and the shop."',
         'content="WoollyDesk のよくある質問：動作環境、パフォーマンス、プライバシー、羊のお世話、ショップ。"'),
    ],
    "support.html": [
        ("<title>WoollyDesk Support</title>", "<title>WoollyDesk — サポート</title>"),
        ('content="Get help with WoollyDesk. Write to vielindevelopment@gmail.com."',
         'content="WoollyDesk のサポート。お問い合わせは vielindevelopment@gmail.com まで。"'),
    ],
    "privacy.html": [
        ("<title>WoollyDesk Privacy</title>", "<title>WoollyDesk — プライバシー</title>"),
        ('content="WoollyDesk privacy policy: no accounts, no ads. Your farm stays on your Mac."',
         'content="WoollyDesk のプライバシーポリシー：アカウントも広告もありません。農場はあなたの Mac の中だけにあります。"'),
    ],
    "index.html": [
        ("</svg>todo.txt</div>", "</svg>やること.txt</div>"),
        # head
        ("<title>WoollyDesk — a sheep farm on your Mac desktop</title>", "<title>WoollyDesk — Mac のデスクトップに羊の農場</title>"),
        ('content="WoollyDesk is a cozy desktop game for macOS: sheep live on your desktop behind your windows. Shear them, trade wool and build a tiny village."',
         'content="WoollyDesk は macOS 向けのほっこりデスクトップゲーム。ウインドウの後ろのデスクトップで羊たちが暮らします。毛を刈って羊毛を売り、小さな村をつくりましょう。"'),

        # hero
        ('<span class="eyebrow">a cozy desktop game</span>', '<span class="eyebrow">ほっこりデスクトップゲーム</span>'),
        ('<h1>A little sheep farm that lives on your <span class="squiggle">desktop<svg',
         '<h1>あなたの<span class="squiggle">デスクトップ<svg'),
        ('</svg></span></h1>', '</svg></span>で暮らす、小さな羊の農場</h1>'),
        ("Sheep graze, play, sleep and grow wool behind your app windows. You look after them between emails, shear them, trade the wool and build a tiny village.",
         "アプリのウインドウの後ろで、羊たちが草を食べ、遊び、眠り、毛を伸ばします。メールの合間にお世話をして、毛を刈り、羊毛を売って、小さな村をつくりましょう。"),
        ("<span><small>Coming soon for Mac</small>Join the waitlist</span>", "<span><small>Mac 版もうすぐ登場</small>ウェイティングリストに登録</span>"),
        ('data-done="Thanks, counted!"', 'data-done="ありがとうございます！"'),
        ("<span data-label>Ask for a version</span>", "<span data-label>対応版をリクエスト</span>"),
        ("<span>macOS 14 or later</span><span>Lives in the menu bar</span><span>Real weather &amp; seasons</span>",
         "<span>macOS 14 以降</span><span>メニューバーに常駐</span><span>実際の天気と季節</span>"),
        ('<div class="note note-a">click the cloud for night', '<div class="note note-a">雲をクリックすると夜に'),
        ('aria-label="A Mac desktop: the farm is the wallpaper, sheep walk behind open windows"',
         'aria-label="Mac のデスクトップ：農場が壁紙になり、開いたウインドウの後ろを羊が歩いています"'),
        ("<b>Notes</b><span>File</span><span>Edit</span><span>View</span><span>Window</span>",
         "<b>メモ</b><span>ファイル</span><span>編集</span><span>表示</span><span>ウインドウ</span>"),
        ('title="WoollyDesk menu: switch day and night"', 'title="WoollyDesk のメニュー：昼と夜を切り替える"'),
        ("<span>Farm</span>", "<span>農場</span>"),
        ("</svg>Projects</div>", "</svg>プロジェクト</div>"),
        ("</svg>Recipes</div>", "</svg>レシピ</div>"),
        ("<span>Saturday</span>", "<span>土曜日</span>"),
        ("<s>answer emails</s><br>buy hay for Clover<br>shear Biscuit<br><s>fix the fence</s><br>make tea",
         "<s>メールの返信</s><br>クローバーの干し草を買う<br>ビスケットの毛刈り<br><s>柵の修理</s><br>お茶をいれる"),
        ("<span>WoollyDesk · Shop</span>", "<span>WoollyDesk・ショップ</span>"),
        ('alt="">Pink Cottage<b>new</b>', 'alt="">ピンクのコテージ<b>NEW</b>'),
        ('alt="">Forest Cottage<b>new</b>', 'alt="">森のコテージ<b>NEW</b>'),
        ('alt="">Lantern<b>new</b>', 'alt="">ランタン<b>NEW</b>'),
        ('<div class="note note-b">sheep wander behind your windows. click one!', '<div class="note note-b">ウインドウの後ろを羊がおさんぽ。クリックしてみて！'),

        # watch
        ('<span class="eyebrow">watch it live</span>', '<span class="eyebrow">ライブで見る</span>'),
        ("<h2>Your desktop, but with grass</h2>", "<h2>いつものデスクトップに、草原を</h2>"),
        ("This little window runs the farm with the game's own sprites. Make it rain or snow, turn the night on, or click a sheep to say hello.",
         "この小さな窓の中で、ゲームと同じイラストの農場が動いています。雨や雪を降らせたり、夜にしたり、羊をクリックしてあいさつしたりしてみましょう。"),
        ('aria-pressed="false">Night</button>', 'aria-pressed="false">夜</button>'),
        ('aria-pressed="false">Rain</button>', 'aria-pressed="false">雨</button>'),
        ('aria-pressed="false">Snow</button>', 'aria-pressed="false">雪</button>'),
        ('aria-pressed="false">Pause</button>', 'aria-pressed="false">一時停止</button>'),
        ('btnPause.textContent = liveFlock.paused ? "Play" : "Pause";', 'btnPause.textContent = liveFlock.paused ? "再生" : "一時停止";'),
        ("sheep graze, wander and nap · at night they sleep and the lanterns come on",
         "羊たちは草を食べ、おさんぽして、お昼寝します。夜になると眠りにつき、ランタンが灯ります"),

        # features
        ('<span class="eyebrow">what happens on the farm</span>', '<span class="eyebrow">農場の毎日</span>'),
        ("<h2>Small lives, slow days</h2>", "<h2>小さな暮らし、ゆっくり流れる日々</h2>"),
        ("<h3>Sheep with their own lives</h3>", "<h3>一匹一匹に、それぞれの暮らし</h3>"),
        ("They get hungry and thirsty, play tag, make friends, pair up, have lambs and grow old. Each one has a personality: playful, shy, curious, calm, social or independent.",
         "おなかがすいたり、のどがかわいたり。鬼ごっこをして、友だちをつくり、ペアになって子羊が生まれ、年をとっていきます。性格もさまざまです：遊び好き、恥ずかしがり屋、好奇心旺盛、おっとり、人なつっこい、マイペース。"),
        ("<h3>Real weather and seasons</h3>", "<h3>実際の天気と季節</h3>"),
        ("Rain fills the troughs, storms send the flock to the barn, autumn leaves pile up and snow drifts in winter. The farm follows the weather where you live.",
         "雨が降れば水飲み桶が満ち、嵐の日は群れが羊小屋へ。秋は落ち葉が積もり、冬は雪の吹きだまりができます。農場の天気は、あなたの住んでいる地域の実際の天気と同じです。"),
        ("<h3>Day and night with your clock</h3>", "<h3>あなたの時計に合わせて昼と夜</h3>"),
        ("Dusk fades in around your real sunset. Lanterns and windows glow, fireflies come out and the sheep go to sleep.",
         "実際の日の入りに合わせて、夕暮れがやってきます。ランタンや窓に明かりが灯り、ホタルが舞い、羊たちは眠りにつきます。"),
        ("<h3>Shear, trade, build</h3>", "<h3>毛刈り、取引、建設</h3>"),
        ("Shear full fleeces, sell the wool at the trading post, mow hay with a scythe and fence in your pens. Gates open with a click.",
         "ふさふさの毛を刈って、羊毛を交易所で売りましょう。大鎌で伸びた草を刈って干し草にし、柵で囲いをつくります。ゲートはクリックひとつで開きます。"),
        ("<h3>Tidy up with real tools</h3>", "<h3>道具を持っておそうじ</h3>"),
        ("Your pointer turns into a broom or a snow shovel. Sweep leaves away with a whoosh and watch them fly.",
         "ポインタがほうきや雪かきスコップに変わります。落ち葉をサッと掃いて、舞い上がるのを眺めましょう。"),
        ("<h3>Never in your way</h3>", "<h3>仕事のじゃまをしません</h3>"),
        ("The farm sits below your windows. Clicks pass through to your files and icons, except on sheep, gates and buildings.",
         "農場はウインドウの後ろにあります。羊やゲート、建物以外のクリックは、そのままファイルやアイコンに届きます。"),

        # compare
        ('<span class="eyebrow">drag the lamp</span>', '<span class="eyebrow">ランプをドラッグ</span>'),
        ("<h2>Sunset happens when yours does</h2>", "<h2>あなたの町と同じ時刻に日が沈みます</h2>"),
        ('alt="The farm by day"', 'alt="昼の農場"'),
        ('alt="The same farm at night, with lit windows and fireflies"', 'alt="夜の同じ農場。窓に明かりが灯り、ホタルが舞っています"'),
        ('<span class="tag d">day</span><span class="tag n">night</span>', '<span class="tag d">昼</span><span class="tag n">夜</span>'),
        ('aria-label="Move between day and night"', 'aria-label="昼と夜を切り替える"'),

        # flock
        ('<span class="eyebrow">meet the flock</span>', '<span class="eyebrow">羊たちをご紹介</span>'),
        ("<h2>Five fleeces, one lamb, lots of opinions</h2>", "<h2>5色の毛に、1匹の子羊。みんな言いたいことがいっぱい</h2>"),
        ("Buy young sheep in the colour you like. Dark fleeces give dark wool, and dark wool sells for more.",
         "好きな色の若い羊を買いましょう。濃い色の羊からは濃色の羊毛がとれ、濃色の羊毛は高く売れます。"),
        ('aria-label="Wool grows back after shearing"', 'aria-label="毛刈りのあと、毛はまた伸びます"'),
        ('alt="">just sheared</div>', 'alt="">刈ったばかり</div>'),
        ('transform-origin:50% 80%">growing back</div>', 'transform-origin:50% 80%">伸びてきた</div>'),
        ('alt="">full and fluffy, ready to shear</div>', 'alt="">ふさふさ、毛刈りどき</div>'),
        ('["white", "Clover", "baa!"]', '["white", "クローバー", "メェ〜！"]'),
        ('["cream", "Biscuit", "more hay?"]', '["cream", "ビスケット", "干し草おかわり？"]'),
        ('["grey", "Pebble", "hmm."]', '["grey", "こいし", "うーん。"]'),
        ('["brown", "Toffee", "tag! you\'re it"]', '["brown", "タフィー", "タッチ！ きみが鬼"]'),
        ('["black", "Rooibos", "I\'m the ram here"]', '["black", "ルイボス", "ここのボスはぼく"]'),
        ('["lamb", "Button", "mama?"]', '["lamb", "ボタン", "ママ？"]'),
        ('["white", "Cloud", "zzz…"]', '["white", "くも", "すやすや…"]'),
        ('`${name}, a ${look === "lamb" ? "lamb" : look + " sheep"}. Pet ${name}.`',
         '`${name}（${look === "lamb" ? "子羊" : "羊"}）をなでる`'),

        # seasons
        ('<span class="eyebrow">four seasons</span>', '<span class="eyebrow">四季</span>'),
        ("<h2>The farm changes with the calendar</h2>", "<h2>カレンダーとともに移りゆく農場</h2>"),
        ('aria-label="Seasons"', 'aria-label="季節"'),
        ('data-s="spring" aria-pressed="false">Spring</button>', 'data-s="spring" aria-pressed="false">春</button>'),
        ('data-s="summer" aria-pressed="true">Summer</button>', 'data-s="summer" aria-pressed="true">夏</button>'),
        ('data-s="autumn" aria-pressed="false">Autumn</button>', 'data-s="autumn" aria-pressed="false">秋</button>'),
        ('data-s="winter" aria-pressed="false">Winter</button>', 'data-s="winter" aria-pressed="false">冬</button>'),
        ('spring: "apple trees blossom, lambs are born and the grass grows fast"', 'spring: "リンゴの花が咲き、子羊が生まれ、草がぐんぐん伸びます"'),
        ('summer: "long days, full fleeces and the best time to shear"', 'summer: "日が長く、毛はふさふさ。毛刈りにいちばんの季節です"'),
        ('autumn: "leaves pile up by the fences: grab the broom"', 'autumn: "柵のそばに落ち葉がたまります。ほうきの出番です"'),
        ('winter: "snow on the roofs, ice on the troughs, hay in the feeders"', 'winter: "屋根には雪、水飲み桶には氷、餌箱には干し草"'),

        # tidy
        ('<span class="eyebrow">grab the broom</span>', '<span class="eyebrow">ほうきを持って</span>'),
        ("<h2>Leaves pile up, snow drifts in</h2>", "<h2>落ち葉が積もり、雪が吹きだまる</h2>"),
        ("In autumn and winter the farm gets messy, and grass under leaves or snow cannot grow. Your pointer turns into a broom or a snow shovel: hold and drag across the farm to clean it.",
         "秋と冬は農場が散らかり、落ち葉や雪の下では草が育ちません。ポインタがほうきや雪かきスコップに変わるので、押したまま農場の上をドラッグしてきれいにしましょう。"),
        ('aria-pressed="true">Autumn leaves</button>', 'aria-pressed="true">秋の落ち葉</button>'),
        ('aria-pressed="false">Winter snow</button>', 'aria-pressed="false">冬の雪</button>'),
        ('id="tidyReset">Make a mess again</button>', 'id="tidyReset">もう一度散らかす</button>'),
        ('<b id="tidyLeft">0</b> piles left', '残り<b id="tidyLeft">0</b>か所'),
        ('aria-label="A farm covered with leaf piles. Hold and drag to sweep them away."',
         'aria-label="落ち葉の山におおわれた農場。押したままドラッグして掃きましょう。"'),
        ("All clean! Clover is happy.", "ピカピカ！ クローバーもうれしそう。"),
        ('id="tidyHint">hold and drag to sweep</p>', 'id="tidyHint">押したままドラッグして掃く</p>'),
        ('m === "autumn" ? "hold and drag to sweep" : "hold and drag to shovel the snow"',
         'm === "autumn" ? "押したままドラッグして掃く" : "押したままドラッグして雪かき"'),
        ('m === "autumn" ? "A farm covered with leaf piles. Hold and drag to sweep them away." : "A farm with snow drifts. Hold and drag to shovel them away."',
         'm === "autumn" ? "落ち葉の山におおわれた農場。押したままドラッグして掃きましょう。" : "雪の吹きだまりがある農場。押したままドラッグして雪かきしましょう。"'),

        # village
        ('<span class="eyebrow">grow a tiny village</span>', '<span class="eyebrow">小さな村をつくろう</span>'),
        ("<h2>Every bag of wool brings a new house closer</h2>", "<h2>羊毛を集めるたびに、新しい家が近づきます</h2>"),
        ("Collect wool to unlock new buildings in the shop. Some are useful, some are just lovely. All of them light up at night: try it.",
         "羊毛を集めると、ショップで新しい建物が解放されます。役に立つものも、ただかわいいだけのものも。夜はどれも明かりが灯ります。ためしてみましょう。"),
        ('<span id="villageLabel">Day</span>', '<span id="villageLabel">昼</span>'),
        ('on ? "Night" : "Day";', 'on ? "夜" : "昼";'),
        ('["barn", "Barn", "Shelter for 4 sheep in rain, snow and at night. Stores 30 more hay.", 110, 15]',
         '["barn", "羊小屋", "雨や雪の日、夜に羊4匹が休める場所。干し草をさらに30保管できます。", 110, 15]'),
        ('["tradingPost", "Trading Post", "A little wool stall. A better deal for your wool.", 45, 8]',
         '["tradingPost", "交易所", "小さな羊毛の売店。羊毛が高く売れます。", 45, 8]'),
        ('["woolStorage", "Wool Storage", "Room for 40 more wool.", 60, 20]',
         '["woolStorage", "羊毛倉庫", "羊毛をさらに40保管できます。", 60, 20]'),
        ('["gardenShed", "Garden Shed", "A cosy blue shed with flower pots.", 90, 35]',
         '["gardenShed", "物置小屋", "植木鉢が並ぶ、居心地のいい青い物置小屋。", 90, 35]'),
        ('["lineHouse", "Little White House", "A small white house with a young tree beside it.", 100, 40]',
         '["lineHouse", "小さな白い家", "若木がそばに立つ、小さな白い家。", 100, 40]'),
        ('["pinkCottage", "Pink Cottage", "A scalloped roof and daisies at the door.", 120, 45]',
         '["pinkCottage", "ピンクのコテージ", "うろこ模様の屋根と、ドアの前に咲くデイジー。", 120, 45]'),
        ('["lavenderCottage", "Lavender Cottage", "Slate roof, green walls, lavender by the door.", 120, 50]',
         '["lavenderCottage", "ラベンダーのコテージ", "スレート屋根に緑の壁、ドアのそばにはラベンダー。", 120, 50]'),
        ('["whiteCottage", "Wooden Cabin", "Round window, red arched door, skis by the wall and lights under the roof.", 130, 55]',
         '["whiteCottage", "木の山小屋", "丸窓と赤いアーチ型のドア、壁にはスキー、屋根の下にはライト。", 130, 55]'),
        ('["forestCottage", "Forest Cottage", "Sage-green walls, a steep black roof and firs on both sides.", 150, 65]',
         '["forestCottage", "森のコテージ", "セージグリーンの壁、急な黒い屋根、両側にはモミの木。", 150, 65]'),
        ('["logCabin", "Red Door Cottage", "A red door, a dormer window and lamps that glow at night.", 160, 70]',
         '["logCabin", "赤いドアのコテージ", "赤いドアと屋根窓。夜はランプが灯ります。", 160, 70]'),
        ('<span>unlocks at ${w} wool</span>', '<span>羊毛${w}で解放</span>'),

        # holidays
        ('<span class="eyebrow">winter holidays</span>', '<span class="eyebrow">冬のホリデー</span>'),
        ("<h2>Deck the farm</h2>", "<h2>農場を飾りつけよう</h2>"),
        ("The shop has a Holiday tab: a Christmas tree with presents, light garlands, knitted stockings, door wreaths, cosy sweaters for your sheep and stars that hang under your menu bar. Everything glows at night. Turn the lights on.",
         "ショップには「ホリデー」のタブがあります。プレゼントつきのクリスマスツリー、ライトのガーランド、編み靴下のガーランド、ドアのリース、羊のためのあったかセーター、そしてメニューバーの下につるす星。夜はぜんぶ光ります。明かりをつけてみましょう。"),
        ('<span id="holidayLabel">Lights off</span>', '<span id="holidayLabel">ライト：オフ</span>'),
        ('on ? "Lights on" : "Lights off";', 'on ? "ライト：オン" : "ライト：オフ";'),
        ('aria-label="A snowy yard with a Christmas tree, light garlands, a stocking line and three houses with wreaths on their doors"',
         'aria-label="雪の庭。クリスマスツリー、ライトのガーランド、靴下のガーランド、ドアにリースをかけた3軒の家"'),
        ('.holiday-cap::before { content: "swipe the yard"; }', '.holiday-cap::before { content: "庭をスワイプ"; }'),
        ("<h3>A sweater for every sheep</h3>", "<h3>どの羊にもセーターを</h3>"),
        ("<p>Six knitted colours. Click a sheep to try the next one.</p>", "<p>手編みのセーターは6色。羊をクリックすると、次の色を試着します。</p>"),
        ('[["red", "Red"], ["green", "Fir Green"], ["cream", "Cream"], ["blue", "Blue"], ["mustard", "Mustard"], ["pink", "Pink"]]',
         '[["red", "赤い"], ["green", "深緑の"], ["cream", "クリーム色の"], ["blue", "青い"], ["mustard", "マスタード色の"], ["pink", "ピンクの"]]'),
        ('nm.textContent = COLORS[k][1] + " Sweater";', 'nm.textContent = COLORS[k][1] + "セーター";'),
        ('img.alt = `A sheep in a ${COLORS[k][1].toLowerCase()} knitted sweater`;', 'img.alt = `${COLORS[k][1]}セーターを着た羊`;'),
        ('["so cosy!", "baa!", "fits perfectly", "warm!", "new look!"]', '["ぬくぬく！", "メェ〜！", "ぴったり", "あったかい！", "イメチェン！"]'),


        # decorate your desktop
        ("<h3>Decorate your desktop too</h3>", "<h3>デスクトップも飾りつけ</h3>"),
        ("Two touches that live outside the farm: stars on threads under your menu bar, and farm-style icons for the folders on your desktop.",
         "農場の外にも、ふたつのお楽しみ。メニューバーの下に糸でつるした星と、デスクトップのフォルダを彩る農場風のアイコンです。"),
        ('aria-label="A Mac desktop with hanging stars under the menu bar and farm-style folder icons"',
         'aria-label="メニューバーの下につり下げスターと、農場風のフォルダアイコンがある Mac のデスクトップ"'),
        ("<b>Finder</b><span>File</span><span>Edit</span><span>View</span>", "<b>Finder</b><span>ファイル</span><span>編集</span><span>表示</span>"),
        ("<span>Notes</span></div><div class=\"body\">hang the stars<br><s>wrap presents</s><br>knit a sweater for Clover",
         "<span>メモ</span></div><div class=\"body\">星を飾る<br><s>プレゼントを包む</s><br>クローバーのセーターを編む"),
        ('style="transform:scale(2.3)">Hanging stars</h4>', 'style="transform:scale(2.3)">つり下げスター</h4>'),
        ("<p>On the Holiday tab of the shop. They sway a little and glow at night.</p>", "<p>ショップの「ホリデー」にあります。ゆらゆら揺れて、夜は光ります。</p>"),
        ('aria-label="Where the stars hang"', 'aria-label="星の位置"'),
        ('id="starsBehind" aria-pressed="false">Behind windows</button>', 'id="starsBehind" aria-pressed="false">ウインドウの後ろ</button>'),
        ('id="starsOver" aria-pressed="true">Over all windows</button>', 'id="starsOver" aria-pressed="true">ウインドウの前</button>'),
        ('alt="">Farm folders</h4>', 'alt="">農場のフォルダ</h4>'),
        ("<p>Turn them on in Settings → Desktop folders.</p>",
         "<p>「設定」 → 「デスクトップのフォルダ」で「フォルダを農場カラーに」をオンにします。</p>"),
        ('aria-label="Folder colours"', 'aria-label="フォルダの色"'),
        ('id="folderSeason" aria-pressed="true">With the season</button>', 'id="folderSeason" aria-pressed="true">季節に合わせる</button>'),
        ('id="folderMixed" aria-pressed="false">Mixed colours</button>', 'id="folderMixed" aria-pressed="false">ミックス</button>'),
        ('aria-label="Season"', 'aria-label="季節"'),
        ('aria-label="One colour for all folders"', 'aria-label="すべてのフォルダを1色に"'),
        ('["Projects", "Photos", "Recipes", "Invoices", "Music", "Garden"]', '["プロジェクト", "写真", "レシピ", "請求書", "ミュージック", "菜園"]'),
        ('[["Meadow green", "#93B784"], ["Sage", "#B9C995"], ["Sky blue", "#8FB0CF"], ["Wool cream", "#EFE3CC"], ["Cottage pink", "#EFB3BE"],',
         '[["牧草のグリーン", "#93B784"], ["セージ", "#B9C995"], ["空色", "#8FB0CF"], ["羊毛のクリーム", "#EFE3CC"], ["コテージピンク", "#EFB3BE"],'),
        ('["Lavender", "#BBA9D6"], ["Hay yellow", "#F2D27A"], ["Pumpkin", "#D98A5E"], ["Barn red", "#C9645B"], ["Kraft brown", "#C9A47A"], ["Snow grey", "#D9DFE6"]]',
         '["ラベンダー", "#BBA9D6"], ["干し草のイエロー", "#F2D27A"], ["パンプキン", "#D98A5E"], ["納屋のレッド", "#C9645B"], ["クラフトブラウン", "#C9A47A"], ["雪のグレー", "#D9DFE6"]]'),
        ('[["spring", "Spring"], ["summer", "Summer"], ["autumn", "Autumn"], ["winter", "Winter"]]', '[["spring", "春"], ["summer", "夏"], ["autumn", "秋"], ["winter", "冬"]]'),
        # Windows request
        ('data-done="Thanks! Your request is counted."', 'data-done="ありがとうございます！ リクエストを受け付けました。"'),
        ("<span>On Windows? Ask for a version</span>", "<span>Windows をお使いですか？ 対応版をリクエスト</span>"),
        # a whole life
        ('<span class="eyebrow">a whole life</span>', '<span class="eyebrow">羊の一生</span>'),
        ("<h2>From a wobbly lamb to an old friend</h2>", "<h2>よちよちの子羊から、長年の友だちへ</h2>"),
        ('<p class="lede">Every sheep lives its own story, at the pace you choose.</p>', '<p class="lede">どの羊も、あなたが選んだペースで、自分だけの物語を生きます。</p>'),
        ("<h3>A lamb is born</h3>", "<h3>子羊が生まれる</h3>"),
        ("<p>Tiny and a little wobbly, it stays close to its mum.</p>", "<p>小さくて、まだ少しよちよち。いつもママのそばにいます。</p>"),
        ("<h3>It grows up and plays</h3>", "<h3>大きくなって、よく遊ぶ</h3>"),
        ("<p>In one sheep year it is grown up. It plays tag, makes friends and shows its personality: playful, shy, curious, calm, social or independent.</p>",
         "<p>羊の1年がたつと、大人になります。鬼ごっこをして、友だちをつくり、性格を見せはじめます：遊び好き、恥ずかしがり屋、好奇心旺盛、おっとり、人なつっこい、マイペース。</p>"),
        ("<h3>It finds a pair</h3>", "<h3>ペアをつくる</h3>"),
        ("<p>Two grown sheep that like to be close become a pair.</p>", "<p>いつもいっしょにいたい大人の羊どうしが、ペアになります。</p>"),
        ("<h3>New lambs arrive</h3>", "<h3>新しい子羊がやってくる</h3>"),
        ("<p>After five farm months a new lamb is born, and the flock grows.</p>", "<p>農場の時間で5か月たつと子羊が生まれ、群れが大きくなります。</p>"),
        ("<h3>A long, calm old age</h3>", "<h3>長く、おだやかな老後</h3>"),
        ("<p>Old sheep rest more. When a very old sheep's time comes, it becomes a soft little cloud that floats up over the farm. Its name stays in your Memories.</p>",
         "<p>年をとった羊は、休む時間が長くなります。とても年をとった羊にその時が来ると、ふんわりした小さな雲になって、農場の空へのぼっていきます。名前は「思い出」に残ります。</p>"),
        ("<p><b>Gentle by design.</b> Sheep never fall ill while your Mac is closed, and health drops only after long neglect, so a busy week is fine. In Settings you choose: lambs on or off, the size of the flock, and whether sheep can pass away at all.</p>",
         "<p><b>やさしいゲームです。</b>Mac を閉じているあいだに羊が病気になることはありません。健康が下がるのは長くお世話をしなかったときだけなので、忙しい一週間でも大丈夫。「設定」では「子羊が生まれる」「群れの上限」「動物が亡くなることがある」を選べます。</p>"),

        # final
        ('aria-label="The farm at night with glowing windows"', 'aria-label="窓に明かりが灯る夜の農場"'),
        ('>ready when you are</span>', '>準備ができたら</span>'),
        ("<h2>Bring the flock home</h2>", "<h2>羊たちをお迎えしよう</h2>"),
        ("WoollyDesk is a menu bar app for macOS. Install it, close your work windows for a second, and say hello.",
         "WoollyDesk は macOS のメニューバーアプリです。インストールしたら、作業中のウインドウを少しだけ閉じて、あいさつしてみましょう。"),
        ("<span>macOS 14 Sonoma or later</span><span>Apple silicon and Intel</span><span>Works offline</span>",
         "<span>macOS 14 Sonoma 以降</span><span>Apple silicon と Intel に対応</span><span>オフラインでも動作</span>"),
        ('<span class="hint" id="hint">pet me!</span>', '<span class="hint" id="hint">なでて！</span>'),
    ],
}
