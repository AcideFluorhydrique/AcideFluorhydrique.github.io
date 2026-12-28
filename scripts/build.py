"""Build the static portfolio pages with Python's standard library."""
from html import escape
import json
from pathlib import Path
from translations import SUMMARIES

ROOT = Path(__file__).resolve().parents[1]
LOGO_SOURCES = json.loads((ROOT / "assets/logos/sources.json").read_text(encoding="utf-8"))
PROJECT_LOGOS = {entry["project"]: entry["file"] for entry in LOGO_SOURCES.values() if "file" in entry}

# Category, name, source, destination label, destination, English and Chinese summaries.
PROJECTS = [
    ("android", "Forkray", "https://github.com/AcideFluorhydrique/V2rayNG", "F-Droid", "https://f-droid.org/packages/io.github.acidefluorhydrique.v2rayng/", "A fork of v2rayNG built from source with freely licensed routing data.", "從原始碼建置的 v2rayNG 分支，使用自由授權的路由資料。"),
    ("android", "Chromium Fdroid", "https://github.com/AcideFluorhydrique/chromium-fdroid", "F-Droid", "https://f-droid.org/packages/org.chromium.chrome.fdroid/", "An unofficial F-Droid build of Chromium for Android.", "非官方的 Android Chromium F-Droid 版本。"),
    ("android", "Chromium Vanilla", "https://github.com/AcideFluorhydrique/chromium", "Obtainium", "https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/AcideFluorhydrique/chromium", "Chromium built from source.", "從原始碼建置的 Chromium。"),
    ("android", "Firefox Fenix", "https://github.com/AcideFluorhydrique/firefox", "Obtainium", "https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/AcideFluorhydrique/firefox", "Firefox built from source with Fenix debug branding.", "使用 Fenix 除錯品牌圖示、從原始碼建置的 Firefox。"),
    ("android", "The Last Carrot", "https://github.com/AcideFluorhydrique/carrot", "F-Droid", "https://f-droid.org/packages/io.github.acidefluorhydrique.carrot/", "A lane tower-defence game without ads, trackers or network access.", "沒有廣告、追蹤器或網路存取的路線塔防遊戲。"),
    ("android", "Guandan", "https://codeberg.org/lanticy/guandan", "F-Droid", "https://f-droid.org/packages/page.codeberg.lanticy.guandan/", "The four-player Chinese card game over local Wi-Fi.", "支援區域 Wi-Fi 四人遊玩的摜蛋遊戲。"),
    ("android", "geminiAssist", "https://github.com/AcideFluorhydrique/geminiAssist", "F-Droid", "https://f-droid.org/packages/io.github.acidefluorhydrique.geminiassist/", "A minimal Android WebView wrapper for Google Gemini.", "簡潔的 Google Gemini Android WebView 應用程式。"),
    ("android", "MapConquer", "https://github.com/AcideFluorhydrique/mapconquer", "Obtainium", "https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/AcideFluorhydrique/mapconquer", "A hex-grid turn-based grand strategy game.", "使用六角網格的回合制大戰略遊戲。"),
    ("android", "Voice Memos", "https://github.com/AcideFluorhydrique/voicememos", "F-Droid", "https://f-droid.org/packages/io.github.acidefluorhydrique.voicememos/", "An iOS-style Android voice recorder with playback and trimming.", "具備播放與剪輯功能的 iOS 風格 Android 錄音程式。"),
    ("android", "EncDNS", "https://codeberg.org/lanticy/encdns", "", "", "A system-wide DNS app. In development.", "系統層級的 DNS 應用程式，開發中。"),
    ("addons", "Twitter IP Region Display", "https://codeberg.org/lanticy/Twitter-IP-Region-Display", "Firefox Add-ons", "https://addons.mozilla.org/firefox/addon/twitter-ip-region-display/", "Displays account region information on X / Twitter.", "在 X／Twitter 顯示帳號的地區資訊。"),
    ("addons", "Chrome Simulator", "https://codeberg.org/lanticy/Chrome-Simulator", "Firefox Add-ons", "https://addons.mozilla.org/firefox/addon/chrome-simulator/", "Presents Firefox as Chrome to sites that check the user agent.", "讓 Firefox 在檢查使用者代理的網站上呈現為 Chrome。"),
    ("addons", "z-Ιiβrαrγ URL Finder", "", "Firefox Add-ons", "https://t.co/CPJ0I2x3XP", "Finds a working Z-Library mirror.", "尋找可用的 Z-Library 鏡像。"),
    ("addons", "cBlock X", "https://codeberg.org/lanticy/cBlock", "Codeberg", "https://codeberg.org/lanticy/cBlock", "A uBlock Origin adaptation with support for Chinese sites.", "針對中文網站調整的 uBlock Origin 分支。"),
    ("services", "DoH Proxy Pro", "https://gitlab.com/HydrofluoricAcid/dns", "GitLab", "https://gitlab.com/HydrofluoricAcid/dns", "A self-hosted DNS-over-HTTPS project for Cloudflare Workers.", "可自行部署於 Cloudflare Workers 的 DNS-over-HTTPS 專案。"),
    ("services", "Google Proxy", "https://github.com/AcideFluorhydrique/google-proxy", "GitHub", "https://github.com/AcideFluorhydrique/google-proxy", "A web project for deploying a Google mirror on Vercel.", "可部署於 Vercel 的 Google 網頁鏡像專案。"),
    ("services", "Blog", "https://blog.lanticy.dpdns.org", "Visit blog", "https://blog.lanticy.dpdns.org", "Notes on projects and other things worth writing about.", "記錄專案與其他值得書寫的事情。"),
    ("desktop", "OpenRouter Chat Assist", "https://github.com/AcideFluorhydrique/OpenRouter-Chat-Assist", "GitHub", "https://github.com/AcideFluorhydrique/OpenRouter-Chat-Assist", "A Python and Tkinter desktop client for the OpenRouter API.", "使用 Python 和 Tkinter 製作的 OpenRouter 桌面用戶端。"),
    ("desktop", "Watermarking Mini Program", "https://codeberg.org/lanticy/Watermarking-Mini-Program", "Codeberg", "https://codeberg.org/lanticy/Watermarking-Mini-Program", "A configurable Pillow script for adding text watermarks to photos.", "使用 Pillow 為照片加入可調整文字浮水印的腳本。"),
]
CONTRIBUTIONS = [
    ("Chrome Mask", "https://github.com/denschub/chrome-mask"),
    ("Find my IP", "https://github.com/maksimowiczm/find-my-ip"),
    ("Bouncer", "https://github.com/justinrdonnelly/bouncer"),
    ("Smoking Tracker", "https://github.com/pintargasper/SmokingTracker"),
    ("Titanium Browser", "https://github.com/jqssun/android-titanium-browser"),
    ("RecorderApp", "https://github.com/tuuhin/RecorderApp"),
    ("v2rayNG", "https://github.com/2dust/v2rayNG"),
    ("Markleaf Android", "https://github.com/jeiel85/markleaf-android"),
]

# Navigation, section names, hero and interface labels.
LOCALES = {
    "": {
        "lang": "en", "nav": ["Projects", "Contributions", "Contact"],
        "hero": "Applied Mathematics · New York University",
        "intro": "I build small, free software tools, from Android apps and browser add-ons to self-hosted services.",
        "cta": "Explore projects", "sections": ["Android apps", "Browser add-ons", "Services & web", "Desktop & scripts"],
        "contrib": "Upstream contributions", "contrib_text": "Projects I also contribute to.",
        "contact": "Get in touch", "contact_text": "For private correspondence, see my email page. Public questions can go to GitHub Issues.",
        "email": "Email details", "issues": "GitHub Issues", "source": "Source", "project": "Project", "in_dev": "In development",
        "all": "Selected work", "theme": "Change color theme", "language": "Language", "top": "Back to top",
        "labels": ["GitHub", "Codeberg", "GitLab", "Blog"],
    },
    "zh": {
        "lang": "zh-Hant", "nav": ["專案", "開源貢獻", "聯絡"],
        "hero": "紐約大學 · 應用數學",
        "intro": "我製作小巧的自由軟體工具，涵蓋 Android 應用程式、瀏覽器附加元件與自架服務。",
        "cta": "瀏覽專案", "sections": ["Android 應用程式", "瀏覽器附加元件", "服務與網站", "桌面工具與腳本"],
        "contrib": "上游開源貢獻", "contrib_text": "我也參與以下專案。",
        "contact": "聯絡我", "contact_text": "私人聯絡請查看電子郵件頁面。公開問題可透過 GitHub Issues 提出。",
        "email": "電子郵件資訊", "issues": "GitHub Issues", "source": "原始碼", "project": "專案", "in_dev": "開發中",
        "all": "專案一覽", "theme": "切換色彩主題", "language": "語言", "top": "返回頂部",
        "labels": ["GitHub", "Codeberg", "GitLab", "部落格"],
    },
    "fr": {
        "lang": "fr", "nav": ["Projets", "Contributions", "Contact"],
        "hero": "Mathématiques appliquées · New York University",
        "intro": "Je crée de petits outils libres, des applications Android aux extensions de navigateur et aux services auto-hébergés.",
        "cta": "Voir les projets", "sections": ["Applications Android", "Extensions de navigateur", "Services et web", "Bureau et scripts"],
        "contrib": "Contributions en amont", "contrib_text": "Je contribue aussi à ces projets.",
        "contact": "Me contacter", "contact_text": "Pour un échange privé, consultez ma page de contact. Les questions publiques peuvent passer par GitHub Issues.",
        "email": "Adresse e-mail", "issues": "GitHub Issues", "source": "Source", "project": "Projet", "in_dev": "En développement",
        "all": "Projets présentés", "theme": "Changer le thème", "language": "Langue", "top": "Retour en haut",
        "labels": ["GitHub", "Codeberg", "GitLab", "Blog"],
    },
    "ja": {
        "lang": "ja", "nav": ["プロジェクト", "貢献", "連絡先"],
        "hero": "ニューヨーク大学 · 応用数学",
        "intro": "Android アプリ、ブラウザー拡張機能、セルフホスト型サービスなど、小さな自由ソフトウェアを作っています。",
        "cta": "プロジェクトを見る", "sections": ["Android アプリ", "ブラウザー拡張機能", "サービスとウェブ", "デスクトップとスクリプト"],
        "contrib": "上流プロジェクトへの貢献", "contrib_text": "以下のプロジェクトにも貢献しています。",
        "contact": "連絡先", "contact_text": "個別の連絡先はメールの案内をご覧ください。公開の質問は GitHub Issues からお願いします。",
        "email": "メールの案内", "issues": "GitHub Issues", "source": "ソース", "project": "プロジェクト", "in_dev": "開発中",
        "all": "プロジェクト一覧", "theme": "テーマを変更", "language": "言語", "top": "ページ上部へ",
        "labels": ["GitHub", "Codeberg", "GitLab", "ブログ"],
    },
}
SOCIALS = ["https://github.com/AcideFluorhydrique", "https://codeberg.org/lanticy",
           "https://gitlab.com/HydrofluoricAcid", "https://blog.lanticy.dpdns.org"]
CATEGORIES = ["android", "addons", "services", "desktop"]
LANG_NAMES = {"": "English", "zh": "中文", "fr": "Français", "ja": "日本語"}
PUBLICATION_TEXT = {
    "": ("Publications", "No publications listed yet."),
    "zh": ("論文", "目前尚無論文。"),
    "fr": ("Publications", "Aucune publication pour le moment."),
    "ja": ("研究業績", "現在、掲載中の研究業績はありません。"),
}


HARMONIC_LABELS = {
    "": "Number of harmonics", "zh": "諧波數量",
    "fr": "Nombre d’harmoniques", "ja": "高調波の数",
}

INFINITY_NOTES = {
    "": "∞ shows the ideal square wave; up to 15 circles are shown.", "zh": "∞ 直接繪製理想方波，最多顯示 15 個圓。",
    "fr": "∞ affiche le créneau idéal, avec 15 cercles au maximum.", "ja": "∞ は理想的な矩形波を表示し、円は最大 15 個表示します。",
}

ANIMATION_LABELS = {
    "": ("Pause", "Play"), "zh": ("暫停", "播放"),
    "fr": ("Pause", "Lecture"), "ja": ("一時停止", "再生"),
}


def fourier_diagram():
    """Static first frame of the same seven-harmonic series used by fourier.js."""
    import math
    t = 0.7
    x, y = 146.0, 115.0
    circles, vectors = [], []
    for n in range(7):
        k = 2 * n + 1
        radius = 46 * 4 / (math.pi * k)
        nx = x + radius * math.cos(k * t)
        ny = y - radius * math.sin(k * t)
        circles.append(f'<circle class="orbit" cx="{x:.3f}" cy="{y:.3f}" r="{radius:.3f}"/>')
        vectors.append(f'<line class="vector" x1="{x:.3f}" y1="{y:.3f}" x2="{nx:.3f}" y2="{ny:.3f}"/>')
        x, y = nx, ny
    points = []
    for i in range(160):
        phase = t - i * 0.05
        value = sum(4 / (math.pi * (2*n+1)) * math.sin((2*n+1)*phase) for n in range(7))
        points.append(f'{304 + i * 204 / 159:.2f},{115 - 46 * value:.2f}')
    wave = 'M' + ' L'.join(points)
    return f"""<svg class="fourier-diagram" viewBox="0 0 516 230" role="img"
          aria-label="Rotating vectors combine to approximate a square wave with seven Fourier harmonics."
          xmlns="http://www.w3.org/2000/svg">
          <defs><pattern id="fourier-grid" width="20" height="20" patternUnits="userSpaceOnUse">
            <path d="M20 0H0V20" fill="none" stroke="currentColor" stroke-width=".7" opacity=".23"/>
          </pattern></defs>
          <rect width="516" height="230" fill="url(#fourier-grid)"/>
          <path d="M8 115H512 M146 12V218 M304 12V218" class="diagram-axis"/>
          <g class="orbits">{"".join(circles)}</g>
          <g class="vectors">{"".join(vectors)}</g>
          <line class="wave-link" x1="{x:.3f}" y1="{y:.3f}" x2="{x:.3f}" y2="{y:.3f}" />
          <line class="wave-bridge" x1="{x:.3f}" y1="{y:.3f}" x2="304" y2="{y:.3f}" />
          <circle class="vector-tip" cx="{x:.3f}" cy="{y:.3f}" r="3.5"/>
          <path class="wave-trace" d="{wave}"/>
        </svg>"""


def render(locale):
    t = LOCALES[locale]
    display_name = "Arielle" if locale == "fr" else "Ariel"
    prefix = "../" if locale else "./"
    e = escape
    language_links = "".join(
        f'<a href="{prefix}{key + "/" if key else ""}" lang="{LOCALES[key]["lang"]}"'
        + (' aria-current="page"' if key == locale else '')
        + f'>{name}</a>' for key, name in LANG_NAMES.items()
    )
    nav = "".join(f'<a href="#{anchor}">{e(label)}</a>' for anchor, label in zip(
        ["projects", "contributions", "contact"], t["nav"]))
    nav += f'<a href="./publications.html">{e(PUBLICATION_TEXT[locale][0])}</a>'
    socials = "".join(f'<a href="{e(url)}">{e(label)} <span aria-hidden="true">↗</span></a>'
                      for url, label in zip(SOCIALS, t["labels"]))
    sections = []
    translated = dict(zip((p[1] for p in PROJECTS), SUMMARIES.get(locale, [])))
    for i, category in enumerate(CATEGORIES):
        cards = []
        for group, name, source, label, url, en, zh in PROJECTS:
            if group != category:
                continue
            summary = zh if locale == "zh" else translated.get(name, en)
            links = []
            if source:
                links.append(f'<a href="{e(source)}">{e(t["source"])} <span aria-hidden="true">↗</span></a>')
            if url and url != source:
                links.append(f'<a href="{e(url)}">{e(t["labels"][3] if name == "Blog" else label)} <span aria-hidden="true">↗</span></a>')
            if url == source and url:
                links = [f'<a href="{e(url)}">{e(label)} <span aria-hidden="true">↗</span></a>']
            if not url:
                links.append(f'<span class="status">{e(t["in_dev"])}</span>')
            logo = PROJECT_LOGOS.get(name, "watermark-tool.svg" if name == "Watermarking Mini Program" else "desktop-tool.svg")
            lang = ""
            cards.append(f'''<article class="project-card">
  <div class="card-top"><img class="project-logo" src="{prefix}assets/logos/{e(logo)}" alt="" width="44" height="44" loading="lazy" decoding="async"><span class="card-index">{len(cards)+1:02}</span></div>
  <h4>{e(name)}</h4><p{lang}>{e(summary)}</p>
  <div class="card-links">{"".join(links)}</div>
</article>''')
        sections.append(f'''<section class="category" id="{category}">
  <div class="category-heading"><span class="section-number">0{i+1}</span><h3>{e(t["sections"][i])}</h3><span class="count">{len(cards):02}</span></div>
  <div class="card-grid">{"".join(cards)}</div>
</section>''')
    contributions = "".join(f'<a class="contribution" href="{e(url)}"><span>{e(name)}</span><span aria-hidden="true">↗</span></a>' for name, url in CONTRIBUTIONS)
    icp = ('<a href="https://icp.gov.moe/?keyword=20250101" target="_blank" rel="noopener noreferrer">'
           '萌ICP备20250101号</a>') if locale == "zh" else ""
    category_nav = "".join(f'<a href="#{key}">{e(label)}</a>' for key, label in zip(CATEGORIES, t["sections"]))
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(t["intro"])}">
  <meta name="color-scheme" content="light dark">
  <title>{display_name} — Open-source portfolio</title>
  <link rel="icon" href="{prefix}favicon.ico">
  <link rel="apple-touch-icon" href="{prefix}nyu-full.png">
  <link rel="stylesheet" href="{prefix}assets/css/main.css">
  <script src="{prefix}assets/js/theme.js" defer></script>
  <script src="{prefix}assets/js/fourier.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">{e(t["all"])}</a>
  <header class="site-header" id="top">
    <div class="header-inner">
      <a class="brand" href="{prefix}{locale + '/' if locale else ''}" aria-label="{display_name} home"><img class="brand-avatar" src="{prefix}assets/images/patchouli-avatar.png" alt="" width="36" height="36"><span>{display_name}</span></a>
      <nav class="main-nav" aria-label="Main">{nav}</nav>
      <div class="header-tools">
        <details class="language"><summary>{e(t["language"])} <span aria-hidden="true">⌄</span></summary><div class="language-list">{language_links}</div></details>
        <button class="theme-toggle" type="button" aria-label="{e(t["theme"])}" title="{e(t["theme"])}">◐</button>
      </div>
    </div>
  </header>
  <main id="main" class="page">
    <section class="hero">
      <div class="hero-copy">
        <p class="eyebrow"><span class="dot"></span> {e(t["hero"])}</p>
        <h1>{display_name}<span class="slash">.</span></h1>
        <p class="intro">{e(t["intro"])}</p>
        <div class="hero-actions"><a class="primary" href="#projects">{e(t["cta"])} <span aria-hidden="true">↓</span></a></div>
        <div class="socials">{socials}</div>
      </div>
      <div class="hero-art" data-fourier>
        <div class="art-top"><span>FOURIER SERIES</span><span><span class="harmonic-count">7</span> HARMONICS</span></div>
        {fourier_diagram()}
        <div class="harmonic-control" hidden>
          <label for="harmonic-n">N · {e(HARMONIC_LABELS[locale])}</label>
          <input id="harmonic-n" type="range" min="1" max="16" step="1" value="7">
          <output for="harmonic-n">7</output>
        </div>
        <p class="infinity-note">{e(INFINITY_NOTES[locale])}</p>
        <div class="art-bottom">
          <math xmlns="http://www.w3.org/1998/Math/MathML" aria-label="Fourier square wave series">
            <mrow>
              <mfrac><mn>4</mn><mi>π</mi></mfrac>
              <munderover><mo>∑</mo><mrow><mi>n</mi><mo>=</mo><mn>0</mn></mrow><mrow class="math-limit"><mi>N</mi><mo>−</mo><mn>1</mn></mrow></munderover>
              <mfrac>
                <mrow><mi mathvariant="normal">sin</mi><mo>(</mo><mo>(</mo><mn>2</mn><mi>n</mi><mo>+</mo><mn>1</mn><mo>)</mo><mi>t</mi><mo>)</mo></mrow>
                <mrow><mn>2</mn><mi>n</mi><mo>+</mo><mn>1</mn></mrow>
              </mfrac>
            </mrow>
          </math>
          <button class="animation-toggle" type="button" hidden
            data-pause="{e(ANIMATION_LABELS[locale][0])}" data-play="{e(ANIMATION_LABELS[locale][1])}">{e(ANIMATION_LABELS[locale][0])}</button>
        </div>
      </div>
    </section>
    <section id="projects" class="work">
      <div class="section-title"><div><p class="eyebrow">PORTFOLIO</p><h2>{e(t["all"])}</h2></div><span class="total">{len(PROJECTS):02} PROJECTS</span></div>
      <nav class="category-nav" aria-label="{e(t["nav"][0])}">{category_nav}</nav>
      {"".join(sections)}
    </section>
    <section id="contributions" class="closing-section">
      <p class="eyebrow">OPEN SOURCE</p><h2>{e(t["contrib"])}</h2><p>{e(t["contrib_text"])}</p>
      <div class="contributions">{contributions}</div>
    </section>
    <section id="contact" class="closing-section contact">
      <p class="eyebrow">CONTACT</p><h2>{e(t["contact"])}</h2><p>{e(t["contact_text"])}</p>
      <div class="contact-links"><a href="https://lanticy.dpdns.org/contact/email/">{e(t["email"])} ↗</a><a href="https://github.com/AcideFluorhydrique/AcideFluorhydrique/issues">{e(t["issues"])} ↗</a></div>
    </section>
  </main>
  <footer class="site-footer"><span>© Ariel 2024</span>{icp}<a href="#top">{e(t["top"])} ↑</a></footer>
</body>
</html>
'''


def render_publications(locale):
    t = LOCALES[locale]
    title, empty = PUBLICATION_TEXT[locale]
    display_name = "Arielle" if locale == "fr" else "Ariel"
    prefix = "../" if locale else "./"
    e = escape
    nav = "".join(
        f'<a href="./index.html#{anchor}">{e(label)}</a>'
        for anchor, label in zip(["projects", "contributions", "contact"], t["nav"])
    )
    nav += f'<a href="./publications.html" aria-current="page">{e(title)}</a>'
    languages = "".join(
        f'<a href="{prefix}{key + "/" if key else ""}publications.html" lang="{LOCALES[key]["lang"]}"'
        + (' aria-current="page"' if key == locale else '')
        + f'>{name}</a>' for key, name in LANG_NAMES.items()
    )
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>{e(title)} — {display_name}</title>
  <link rel="icon" href="{prefix}favicon.ico">
  <link rel="apple-touch-icon" href="{prefix}nyu-full.png">
  <link rel="stylesheet" href="{prefix}assets/css/main.css">
  <script src="{prefix}assets/js/theme.js" defer></script>
</head>
<body>
  <header class="site-header" id="top">
    <div class="header-inner">
      <a class="brand" href="./index.html"><img class="brand-avatar" src="{prefix}assets/images/patchouli-avatar.png" alt="" width="36" height="36"><span>{display_name}</span></a>
      <nav class="main-nav" aria-label="Main">{nav}</nav>
      <div class="header-tools">
        <details class="language"><summary>{e(t["language"])} <span aria-hidden="true">⌄</span></summary><div class="language-list">{languages}</div></details>
        <button class="theme-toggle" type="button" aria-label="{e(t["theme"])}" title="{e(t["theme"])}">◐</button>
      </div>
    </div>
  </header>
  <main class="page empty-page">
    <p class="eyebrow">OPEN SOURCE</p>
    <h1>{e(title)}</h1>
    <p class="intro">{e(empty)}</p>
  </main>
  <footer class="site-footer"><span>© Ariel 2024</span><a href="#top">{e(t["top"])} ↑</a></footer>
</body>
</html>
'''


def main():
    for locale in LOCALES:
        path = ROOT / locale / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(locale), encoding="utf-8")
        (path.parent / "publications.html").write_text(render_publications(locale), encoding="utf-8")
    for filename, locale in [("fr.html", "fr"), ("ja.html", "ja"), ("zh-cn.html", "zh")]:
        (ROOT / filename).write_text(
            f'<!doctype html>\n<html lang="{LOCALES[locale]["lang"]}"><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0; url=./{locale}/"><title>{"Arielle" if locale == "fr" else "Ariel"}</title>'
            f'</head><body><a href="./{locale}/">Continue</a></body></html>\n', encoding="utf-8")


if __name__ == "__main__":
    main()
