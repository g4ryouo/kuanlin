#!/usr/bin/env python3
"""
寬林有限公司 KUANLIN — 靜態官網建置腳本
產出 16 個核心頁面、sitemap.xml、robots.txt，全站符合 V3 SEO 規格與 Vercel 建築網格設計系統。
"""
import json
import os
from datetime import date

SITE_URL = "https://www.kuanlin.tw"
GA4_ID = "G-E3BNPYLHHM"  # 寬林有限公司官網 GA4 評估 ID
GSC_META_CONTENT = "0oKAYG2KfuXfZpWACbSlV7zhi1GyA_1KkTsbhjm7ng8"  # Google Search Console 驗證碼
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GOOGLE_MAPS_URL = "https://www.google.com/maps/place/%E5%AF%AC%E6%9E%97%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/data=!4m2!3m1!1s0x0:0xe6869320367d981c"

ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": ["Organization", "LocalBusiness"],
    "@id": f"{SITE_URL}/#organization",
    "name": "寬林有限公司",
    "alternateName": "KUANLIN",
    "url": SITE_URL,
    "logo": f"{SITE_URL}/assets/img/kuanlin-logo.png",
    "image": f"{SITE_URL}/assets/img/og-cover.png",
    "telephone": "+886-2-2885-6669",
    "email": "jack@kuanlin.tw",
    "taxID": "23631768",
    "description": "專注於企業總部、商辦空間與廠辦之機電（MEP）與弱電（ELV）系統整合工程，以單一窗口提供電氣、結構化佈線、企業資訊機房、監視門禁、視聽系統、中央監控與空調夥伴協作整合交付。",
    "knowsAbout": [
        "商辦機電工程 (MEP)",
        "企業弱電系統整合 (ELV)",
        "結構化佈線與光纖骨幹",
        "企業資訊機房建置 (N+1 UPS 與環控)",
        "企業監視與門禁讀卡系統",
        "會議室視聽與視訊系統整合",
        "商辦中央監控系統 (BMS)",
        "空調與給排水工程介面協作",
        "As-built 竣工圖與測試報告交付",
    ],
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "sales",
        "name": "陳冠璋（專案經理）",
        "telephone": "+886-2-2885-6669",
        "email": "jack@kuanlin.tw",
        "areaServed": "TW",
        "availableLanguage": ["zh-Hant"],
    },
    "hasMap": GOOGLE_MAPS_URL,
    "sameAs": [
        "https://jack.kuanlin.tw/",
        GOOGLE_MAPS_URL,
    ],
    "areaServed": [
        {"@type": "City", "name": "台北市"},
        {"@type": "City", "name": "新北市"},
        {"@type": "City", "name": "桃園市"},
        {"@type": "City", "name": "新竹市"},
        {"@type": "AdministrativeArea", "name": "新竹縣"},
    ],
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "08:30",
            "closes": "17:30",
        }
    ],
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "通河街 171 號 1 樓",
        "addressLocality": "士林區",
        "addressRegion": "台北市",
        "postalCode": "111",
        "addressCountry": "TW",
    },
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "企業機電（MEP）與弱電（ELV）六大核心工程服務",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "電氣工程", "url": f"{SITE_URL}/services/electrical/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "結構化佈線", "url": f"{SITE_URL}/services/network-cabling/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "企業資訊機房建置", "url": f"{SITE_URL}/services/it-room/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "監視與門禁系統", "url": f"{SITE_URL}/services/security/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "視聽系統工程", "url": f"{SITE_URL}/services/audiovisual/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "中央監控整合 (BMS)", "url": f"{SITE_URL}/services/bms-monitoring/"}},
        ],
    },
}

NAV_ITEMS = [
    ("/", "首頁"),
    ("/services/", "整合服務"),
    ("/capabilities/", "整合能力"),
    ("/solutions/", "適用場域"),
    ("/projects/", "工程實績"),
    ("/about/", "關於寬林"),
    ("/faq/", "常見問題"),
]


def ga4_snippet() -> str:
    if not GA4_ID:
        return "<!-- GA4 追蹤碼：於 build_site.py 填入 GA4_ID 後自動啟用 -->"
    return f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA4_ID}', {{ anonymize_ip: true }});
</script>"""


def render_page(
    path: str,
    title: str,
    description: str,
    body_html: str,
    breadcrumbs: list[tuple[str, str]] | None = None,
    extra_schema: list[dict] | None = None,
    noindex: bool = False,
    og_image: str | None = None,
    og_type: str = "website",
    preload_hero: str | None = None,
) -> None:
    canonical = f"{SITE_URL}{path}"
    schemas = [ORG_SCHEMA]
    if path == "/":
        schemas.append({
            "@context": "https://schema.org",
            "@type": "WebSite",
            "@id": f"{SITE_URL}/#website",
            "name": "寬林有限公司",
            "alternateName": "KUANLIN",
            "url": SITE_URL,
            "inLanguage": "zh-Hant",
            "publisher": {"@id": f"{SITE_URL}/#organization"},
        })
    if breadcrumbs:
        schemas.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": name,
                    "item": f"{SITE_URL}{href}",
                }
                for idx, (name, href) in enumerate(breadcrumbs)
            ],
        })
    if extra_schema:
        schemas.extend(extra_schema)

    schema_tags = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas
    )

    nav_links = "\n".join(
        f'<a class="nav-link" href="{href}"{" aria-current=\"page\"" if href == path else ""}>{label}</a>'
        for href, label in NAV_ITEMS
    )
    mobile_links = "\n".join(
        f'<a href="{href}">{label}</a>' for href, label in NAV_ITEMS
    )

    bc_html = ""
    if breadcrumbs:
        items = "".join(
            f'<li><a href="{href}">{name}</a></li>' if i < len(breadcrumbs) - 1 else f'<li aria-current="page">{name}</li>'
            for i, (name, href) in enumerate(breadcrumbs)
        )
        bc_html = f'<nav class="breadcrumb" aria-label="麵包屑導覽"><div class="container"><ol>{items}</ol></div></nav>'

    robots_meta = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    og_img_url = f"{SITE_URL}{og_image}" if og_image else f"{SITE_URL}/assets/img/og-cover.png"
    preload_tag = f'<link rel="preload" as="image" href="{preload_hero}" fetchpriority="high">' if preload_hero else ""

    direct_bar_html = ""
    if path not in ("/contact/", "/404.html"):
        direct_bar_html = """
  <section class="direct-bar" aria-label="快速聯繫寬林與陳冠璋">
    <div class="container direct-bar-inner">
      <div>
        <h2>有商辦機電、弱電或機房整合需求？</h2>
        <p>由專案經理 <strong>陳冠璋</strong> 單一窗口對接｜公司電話 <a href="tel:+886228856669" class="num" style="text-decoration:underline;" data-contact-method="phone">02-2885-6669</a>｜手機 <a href="tel:+886928055351" class="num" style="text-decoration:underline;" data-contact-method="mobile">0928-055-351</a></p>
      </div>
      <div class="direct-bar-actions">
        <a class="btn btn-primary" href="https://jack.kuanlin.tw/" target="_blank" rel="noopener" data-contact-method="digital_card">聯繫陳冠璋（數位名片）</a>
        <a class="btn btn-secondary" href="/contact/" data-cta="direct_bar_form">填寫專案諮詢單</a>
        <a class="btn btn-secondary" href="/" data-cta="direct_bar_home">回寬林首頁</a>
      </div>
    </div>
  </section>"""

    html = f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#fafafa">
  <title>{title}</title>
  <meta name="description" content="{description}">
  {robots_meta}
  <meta name="google-site-verification" content="{GSC_META_CONTENT}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/favicon.ico?v=2" sizes="any">
  <link rel="icon" type="image/png" href="/favicon-48.png?v=2" sizes="48x48">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2" sizes="180x180">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="zh_TW">
  <meta property="og:site_name" content="寬林有限公司">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_img_url}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{og_img_url}">
  {preload_tag}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap">
  <link rel="stylesheet" href="/assets/css/styles.css">
  {ga4_snippet()}
  {schema_tags}
</head>
<body>
  <div class="brand-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="/" aria-label="寬林有限公司首頁">
        <img src="/assets/img/kuanlin-logo.png" alt="寬林有限公司" width="115" height="48">
      </a>
      <nav class="nav-desktop" aria-label="主導覽">
        {nav_links}
        <a class="nav-cta" href="/contact/" data-cta="header_contact">聯絡諮詢</a>
      </nav>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" data-nav-toggle>選單</button>
    </div>
    <nav id="mobile-menu" class="nav-mobile" aria-label="行動版導覽" data-nav-mobile>
      {mobile_links}
      <a href="/contact/" data-cta="mobile_contact">聯絡諮詢</a>
    </nav>
  </header>

  {bc_html}

  <main>
    {body_html}
  </main>
  {direct_bar_html}

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <img src="/assets/img/kuanlin-logo.png" alt="寬林有限公司" width="101" height="42" style="height:42px;width:auto;margin-bottom:14px;">
          <p style="margin:0;font-size:14px;color:var(--muted);max-width:34ch;">
            專注於企業總部與商辦空間，以單一窗口整合機電、弱電與專業協力團隊，提供從需求盤點、介面協調到測試驗收的完整交付。
          </p>
        </div>
        <div>
          <p class="footer-title">六大核心服務</p>
          <ul class="footer-links">
            <li><a href="/services/electrical/">電氣工程</a></li>
            <li><a href="/services/network-cabling/">結構化佈線</a></li>
            <li><a href="/services/it-room/">企業資訊機房</a></li>
            <li><a href="/services/security/">監視與門禁系統</a></li>
            <li><a href="/services/audiovisual/">視聽系統工程</a></li>
            <li><a href="/services/bms-monitoring/">中央監控整合</a></li>
          </ul>
        </div>
        <div>
          <p class="footer-title">網站導覽</p>
          <ul class="footer-links">
            <li><a href="/capabilities/">MEP＋ELV 整合能力</a></li>
            <li><a href="/solutions/">適用場域與解決方案</a></li>
            <li><a href="/projects/">工程實績</a></li>
            <li><a href="/about/">關於寬林</a></li>
            <li><a href="/faq/">常見問題</a></li>
            <li><a href="/guides/">工程規劃指南總覽</a></li>
            <li><a href="/guides/office-mep-elv-checklist/">商辦機弱電檢核指南</a></li>
            <li><a href="/guides/it-room-planning/">企業機房規劃指南</a></li>
            <li><a href="/privacy/">隱私政策</a></li>
          </ul>
        </div>
        <div>
          <p class="footer-title">聯絡資訊</p>
          <ul class="footer-links">
            <li>窗口：<a href="https://jack.kuanlin.tw/" target="_blank" rel="noopener" data-contact-method="digital_card" style="color:var(--blue);font-weight:600;">陳冠璋 數位名片</a></li>
            <li>電話：<a href="tel:+886228856669" class="num" data-contact-method="phone">02-2885-6669</a></li>
            <li>信箱：<a href="mailto:jack@kuanlin.tw" data-contact-method="email">jack@kuanlin.tw</a></li>
            <li>地址：<a href="{GOOGLE_MAPS_URL}" target="_blank" rel="noopener" data-contact-method="google_maps">台北市士林區通河街 171 號 1 樓</a></li>
            <li>統編：<span class="num">23631768</span></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© {date.today().year} 寬林有限公司 版權所有</span>
        <span>MEP &amp; ELV Systems Integration</span>
      </div>
    </div>
  </footer>
  <div class="brand-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div>

  <nav class="mobile-dock" aria-label="手機快速聯繫">
    <a href="tel:+886228856669" data-contact-method="mobile_dock_phone">撥打電話</a>
    <a href="https://jack.kuanlin.tw/" target="_blank" rel="noopener" data-contact-method="mobile_dock_card">冠璋名片</a>
    <a class="dock-primary" href="/contact/" data-cta="mobile_dock_form">專案諮詢</a>
  </nav>

  <script src="/assets/js/main.js" defer></script>
</body>
</html>
"""

    if path == "/":
        out_path = os.path.join(BASE_DIR, "index.html")
    elif path == "/404.html":
        out_path = os.path.join(BASE_DIR, "404.html")
    else:
        rel = path.strip("/")
        out_dir = os.path.join(BASE_DIR, rel)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "index.html")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)


def build_all() -> list[str]:
    indexable_urls: list[str] = []

    service_cards_html = """
            <div data-carousel-wrap>
              <div class="mobile-pill-tabs" role="tablist" aria-label="快速切換六大核心服務">
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="true">電氣工程</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">結構化佈線</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">資訊機房</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">監視門禁</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">視聽系統</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">中央監控</button>
              </div>
              <div class="grid-3 mobile-carousel">
              <a class="service-item" href="/services/electrical/">
                <img class="service-thumb" src="/assets/img/projects/jarlly-hq.webp" alt="電氣工程與商辦照明配電實景" width="640" height="400" loading="lazy">
                <h3>電氣工程</h3>
                <p>配電系統、動力用電、照明控制、插座迴路、盤體配置與商空電力介面。</p>
                <div class="service-tags"><span class="service-tag">配電系統</span><span class="service-tag">動力設備</span><span class="service-tag">照明系統</span></div>
                <span class="text-link">了解電氣工程</span>
              </a>
              <a class="service-item" href="/services/network-cabling/">
                <img class="service-thumb" src="/assets/img/projects/andes-rack.webp" alt="企業機櫃結構化佈線與整齊跳線工藝實景" width="640" height="400" loading="lazy">
                <h3>結構化佈線</h3>
                <p>企業網路、語音、光纖骨幹與資訊點位規劃、理線施工、測試與標示。</p>
                <div class="service-tags"><span class="service-tag">網路佈線</span><span class="service-tag">光纖骨幹</span><span class="service-tag">測試標示</span></div>
                <span class="text-link">了解結構化佈線</span>
              </a>
              <a class="service-item" href="/services/it-room/">
                <img class="service-thumb" src="/assets/img/projects/quanta-storage.webp" alt="企業資訊機房與總部建置實景" width="640" height="400" loading="lazy">
                <h3>企業資訊機房</h3>
                <p>機櫃配置、供電與接地、UPS 不斷電系統、線路整理與空調環控介面。</p>
                <div class="service-tags"><span class="service-tag">機櫃系統</span><span class="service-tag">不斷電 UPS</span><span class="service-tag">空調環控</span></div>
                <span class="text-link">了解資訊機房</span>
              </a>
              <a class="service-item" href="/services/security/">
                <img class="service-thumb" src="/assets/img/services/security-reader.webp" alt="企業門禁讀卡與影像監控實景" width="640" height="400" loading="lazy">
                <h3>監視與門禁系統</h3>
                <p>影像監控、門禁讀卡管制、對講系統與企業出入口安全介面整合。</p>
                <div class="service-tags"><span class="service-tag">影像監控</span><span class="service-tag">門禁管制</span><span class="service-tag">消防連動</span></div>
                <span class="text-link">了解監視門禁</span>
              </a>
              <a class="service-item" href="/services/audiovisual/">
                <img class="service-thumb" src="/assets/img/services/av-conference.webp" alt="企業會議室視聽顯示與視訊整合實景" width="640" height="400" loading="lazy">
                <h3>視聽系統工程</h3>
                <p>會議室大型顯示、投影與電視安裝、擴聲收音、視訊會議與環控整合。</p>
                <div class="service-tags"><span class="service-tag">會議視聽</span><span class="service-tag">大型顯示</span><span class="service-tag">擴聲收音</span></div>
                <span class="text-link">了解視聽系統</span>
              </a>
              <a class="service-item" href="/services/bms-monitoring/">
                <img class="service-thumb" src="/assets/img/projects/nitori-retail.webp" alt="商業空間設備與中央監控整合實景" width="640" height="400" loading="lazy">
                <h3>中央監控整合</h3>
                <p>電力、設備、環境與空調監控平台整合，集中告警管理與運轉可視化。</p>
                <div class="service-tags"><span class="service-tag">設備監控</span><span class="service-tag">告警管理</span><span class="service-tag">運轉分析</span></div>
                <span class="text-link">了解中央監控</span>
              </a>
              </div>
              <div class="mobile-swipe-hint">
                <span>點上方標籤或左右滑動切換服務</span>
                <span class="num" data-carousel-counter>1 / 6</span>
              </div>
            </div>"""

    editorial_diagram_svg = """
            <div class="arch-diagram" data-reveal>
              <div class="arch-diagram-desktop">
              <svg viewBox="0 0 1120 360" role="img" aria-label="寬林 MEP 機電與 ELV 弱電單一窗口整合架構圖">
                <defs>
                  <pattern id="bp-grid" width="24" height="24" patternUnits="userSpaceOnUse">
                    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#f0f0f0" stroke-width="1"/>
                  </pattern>
                </defs>
                <rect x="0" y="0" width="1120" height="360" fill="#ffffff"/>
                <rect x="1" y="1" width="1118" height="358" fill="url(#bp-grid)" stroke="#e4e4e4"/>

                <!-- Left column: MEP & Building Interfaces -->
                <text x="36" y="42" font-size="13" font-weight="700" fill="#686b6f" letter-spacing="1.5">MEP 機電與協力介面</text>
                <g class="diagram-node">
                  <rect x="36" y="60" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="54" y="84" font-size="15" font-weight="700" fill="#1a1a1a">電氣配電與動力迴路</text>
                  <text x="54" y="103" font-size="12" fill="#686b6f">盤體配置・照明控制・工作站電力</text>
                </g>
                <g class="diagram-node">
                  <rect x="36" y="128" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="54" y="152" font-size="15" font-weight="700" fill="#1a1a1a">空調工程夥伴協作</text>
                  <text x="54" y="171" font-size="12" fill="#686b6f">機電介面協調・機房精密空調對接</text>
                </g>
                <g class="diagram-node">
                  <rect x="36" y="196" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="54" y="220" font-size="15" font-weight="700" fill="#1a1a1a">給排水與建築介面</text>
                  <text x="54" y="239" font-size="12" fill="#686b6f">給排水監控・裝修封板時程配合</text>
                </g>
                <g class="diagram-node">
                  <rect x="36" y="264" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="54" y="288" font-size="15" font-weight="700" fill="#1a1a1a">消防安全連動介面</text>
                  <text x="54" y="307" font-size="12" fill="#686b6f">門禁緊急釋放・廣播告警銜接</text>
                </g>

                <!-- Animated converging flow lines (Left -> Center) -->
                <path class="diagram-flow-line" d="M 308 87 C 358 87, 358 156, 408 156" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 155 C 354 155, 360 172, 408 172" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 223 C 354 223, 360 192, 408 192" fill="none" stroke="#2eab5a" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 291 C 358 291, 358 210, 408 210" fill="none" stroke="#a9582a" stroke-width="1.6"/>

                <!-- Center Hub: Kuanlin Single Window -->
                <rect x="408" y="64" width="304" height="232" rx="6" fill="#16181a"/>
                <rect x="408" y="64" width="100" height="5" fill="#0288d1"/>
                <rect x="508" y="64" width="76" height="5" fill="#ee8419"/>
                <rect x="584" y="64" width="68" height="5" fill="#2eab5a"/>
                <rect x="652" y="64" width="60" height="5" fill="#a9582a"/>

                <text x="560" y="108" text-anchor="middle" font-size="12" font-weight="600" fill="#ee8419" letter-spacing="2">SINGLE WINDOW</text>
                <text x="560" y="142" text-anchor="middle" font-size="22" font-weight="700" fill="#ffffff">寬林單一窗口整合中樞</text>
                <line x1="444" y1="162" x2="676" y2="162" stroke="#33373b"/>
                <text x="560" y="192" text-anchor="middle" font-size="14" fill="#d1d5db">01 圖面介面核對與分工界定</text>
                <text x="560" y="218" text-anchor="middle" font-size="14" fill="#d1d5db">02 現場跨工種施工排程統籌</text>
                <text x="560" y="244" text-anchor="middle" font-size="14" fill="#d1d5db">03 點位測試・標示・As-built 竣工圖</text>
                <text x="560" y="278" text-anchor="middle" font-size="13" font-weight="600" fill="#ffffff">系統可以很多，窗口只要一個</text>

                <!-- Animated converging flow lines (Right -> Center) -->
                <path class="diagram-flow-line-rev" d="M 712 156 C 762 156, 762 87, 812 87" fill="none" stroke="#ee8419" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 172 C 760 172, 766 155, 812 155" fill="none" stroke="#ee8419" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 192 C 760 192, 766 223, 812 223" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 210 C 762 210, 762 291, 812 291" fill="none" stroke="#2eab5a" stroke-width="1.6"/>

                <!-- Right column: ELV Smart Systems -->
                <text x="812" y="42" font-size="13" font-weight="700" fill="#686b6f" letter-spacing="1.5">ELV 弱電與智慧系統</text>
                <g class="diagram-node">
                  <rect x="812" y="60" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="830" y="84" font-size="15" font-weight="700" fill="#1a1a1a">結構化佈線與光纖骨幹</text>
                  <text x="830" y="103" font-size="12" fill="#686b6f">Cat.6A 點位・橋架理線・測試報告</text>
                </g>
                <g class="diagram-node">
                  <rect x="812" y="128" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="830" y="152" font-size="15" font-weight="700" fill="#1a1a1a">企業資訊機房建置</text>
                  <text x="830" y="171" font-size="12" fill="#686b6f">機櫃配置・N+1 UPS・接地與環控</text>
                </g>
                <g class="diagram-node">
                  <rect x="812" y="196" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="830" y="220" font-size="15" font-weight="700" fill="#1a1a1a">監視門禁與安全管制</text>
                  <text x="830" y="239" font-size="12" fill="#686b6f">讀卡門禁・影像監控・對講系統</text>
                </g>
                <g class="diagram-node">
                  <rect x="812" y="264" width="272" height="54" rx="4" fill="#fafafa" stroke="#d4d4d4"/>
                  <text x="830" y="288" font-size="15" font-weight="700" fill="#1a1a1a">會議室視聽與中央監控</text>
                  <text x="830" y="307" font-size="12" fill="#686b6f">大型顯示・視訊擴聲・設備告警平台</text>
                </g>
              </svg>
              </div>

              <div class="arch-diagram-mobile" aria-label="寬林 MEP 機電與 ELV 弱電單一窗口整合架構（行動版）">
                <p class="m-diag-group-label">MEP 機電與協力介面</p>
                <div class="m-diag-grid">
                  <div class="m-diag-node"><strong>電氣配電與動力</strong><span>盤體・照明・工作站電力</span></div>
                  <div class="m-diag-node"><strong>空調夥伴協作</strong><span>機電介面・機房精密空調</span></div>
                  <div class="m-diag-node"><strong>給排水與建築介面</strong><span>給排水監控・裝修封板配合</span></div>
                  <div class="m-diag-node"><strong>消防安全連動</strong><span>門禁緊急釋放・告警銜接</span></div>
                </div>

                <svg class="m-diag-connectors" viewBox="0 0 320 30" preserveAspectRatio="none" aria-hidden="true">
                  <path class="diagram-flow-line" d="M 80 0 C 80 18, 130 14, 145 30" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                  <path class="diagram-flow-line" d="M 240 0 C 240 18, 190 14, 175 30" fill="none" stroke="#2eab5a" stroke-width="1.6"/>
                </svg>

                <div class="m-diag-hub">
                  <div class="brand-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
                  <div class="m-diag-hub-body">
                    <div class="m-diag-hub-tag">SINGLE WINDOW</div>
                    <h3>寬林單一窗口整合中樞</h3>
                    <ul class="m-diag-hub-list">
                      <li>01 圖面介面核對與分工界定</li>
                      <li>02 現場跨工種施工排程統籌</li>
                      <li>03 點位測試・標示・As-built 竣工圖</li>
                    </ul>
                    <p class="m-diag-hub-foot">系統可以很多，窗口只要一個</p>
                  </div>
                </div>

                <svg class="m-diag-connectors" viewBox="0 0 320 30" preserveAspectRatio="none" aria-hidden="true">
                  <path class="diagram-flow-line-rev" d="M 145 0 C 130 16, 80 12, 80 30" fill="none" stroke="#ee8419" stroke-width="1.6"/>
                  <path class="diagram-flow-line-rev" d="M 175 0 C 190 16, 240 12, 240 30" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                </svg>

                <p class="m-diag-group-label">ELV 弱電與智慧系統</p>
                <div class="m-diag-grid">
                  <div class="m-diag-node"><strong>結構化佈線與光纖</strong><span>Cat.6A・橋架理線・測試</span></div>
                  <div class="m-diag-node"><strong>企業資訊機房</strong><span>機櫃・N+1 UPS・環控</span></div>
                  <div class="m-diag-node"><strong>監視門禁系統</strong><span>讀卡門禁・影像監控</span></div>
                  <div class="m-diag-node"><strong>視聽與中央監控</strong><span>大型顯示・擴聲・設備告警</span></div>
                </div>
              </div>
            </div>"""

    client_logos_items = """
              <div class="logo-tile"><img src="/assets/img/clients/andes.webp" alt="晶心科技" width="242" height="110" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/tdk.webp" alt="東電化 TDK" width="280" height="59" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/shinhsin.webp" alt="欣欣天然氣" width="280" height="46" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/systex.webp" alt="精誠資訊" width="280" height="98" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/aurora.webp" alt="震旦集團" width="280" height="104" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/teamplus.webp" alt="互動資通" width="280" height="41" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/settour.webp" alt="東南旅行社" width="280" height="63" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/nitori.webp" alt="宜得利家居" width="198" height="110" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/sushiro.webp" alt="壽司郎" width="280" height="55" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/kurasushi.webp" alt="藏壽司" width="280" height="44" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/matsuya.webp" alt="松屋 Matsuya" width="250" height="91" loading="lazy"></div>
              <div class="logo-tile"><img src="/assets/img/clients/ntut.webp" alt="國立臺北科技大學" width="280" height="44" loading="lazy"></div>"""

    single_window_band = f"""
        <section class="section section-dark">
          <div class="container">
            <div class="section-header" data-reveal>
              <div>
                <h2>系統可以很多，窗口只要一個</h2>
                <p>寬林負責整體規劃、跨工種介面協調與測試交付，同步整合空調、給排水等專業協力夥伴。</p>
              </div>
              <a class="btn btn-secondary" href="/capabilities/" data-cta="band_capabilities">了解整合能力</a>
            </div>
            {editorial_diagram_svg}
          </div>
        </section>"""

    # 01. 首頁
    render_page(
        path="/",
        title="寬林有限公司｜企業總部與商辦機電・弱電系統整合",
        description="寬林聚焦企業總部及商辦空間的機電（MEP）與弱電（ELV）系統整合，以單一窗口協調電力、佈線、機房、門禁、視聽、中控與空調介面，提供完整專案交付。",
        preload_hero="/assets/img/projects/andes-hq.webp",
        body_html=f"""
        <section class="hero">
          <div class="container hero-grid">
            <div class="hero-copy">
              <div class="hero-brand-mark"><span class="mini-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span>台北士林・企業總部機電與弱電整合</div>
              <h1>企業總部・商辦空間<br>機電與弱電，一個窗口整合完成</h1>
              <p class="hero-lead">從電力、照明與給排水介面，到結構化佈線、資訊機房、監視門禁、視聽與中央監控，寬林統整跨系統介面、施工管理與測試交付。</p>
              <div class="hero-actions">
                <a class="btn btn-primary" href="/contact/" data-cta="hero_consult">討論商空專案</a>
                <a class="btn btn-secondary" href="/projects/" data-cta="hero_projects">檢視工程實績</a>
              </div>
              <div class="kpi-strip">
                <div class="kpi-item">
                  <strong class="num" data-count-to="10" data-count-suffix="+ 年">10+ 年</strong>
                  <span>深耕商辦機弱電實戰</span>
                </div>
                <div class="kpi-item">
                  <strong class="num" data-count-to="300" data-count-suffix="+ 家">300+ 家</strong>
                  <span>企業與商空實戰經驗</span>
                </div>
                <div class="kpi-item">
                  <strong class="num" data-count-to="1600" data-count-suffix=" 坪">1,600 坪</strong>
                  <span>跨 5 樓層總部整合實績</span>
                </div>
                <div class="kpi-item">
                  <strong class="num" data-count-to="1" data-count-suffix=" 個窗口">1 個窗口</strong>
                  <span>整合 6 大核心系統</span>
                </div>
              </div>
            </div>
            <div class="hero-media">
              <img class="hero-photo" src="/assets/img/projects/andes-hq.webp" alt="晶心科技新竹總部機電與弱電系統整合實景" width="1280" height="960" data-parallax>
              <div class="hero-glass-badge">
                <span><i class="hero-glass-dot" aria-hidden="true"></i><strong>晶心科技新竹總部</strong>（7F–11F・約 1,600 坪）</span>
                <span>電氣・弱電・視聽・中控</span>
              </div>
            </div>
          </div>
        </section>

        <section class="section">
          <div class="container " style="padding-block:40px;">
            <div class="section-header" style="margin-bottom:20px;">
              <div>
                <h2 style="font-size:18px;font-weight:700;color:var(--ink-secondary);">服務與合作企業場域實績</h2>
              </div>
            </div>
            <div class="marquee-viewport" aria-label="合作企業客戶 Logo 輪播牆">
              <div class="marquee-track">
                {client_logos_items}
                <div style="display:contents;" aria-hidden="true">{client_logos_items}</div>
              </div>
            </div>
          </div>
        </section>

        <section class="section section-white" data-reveal>
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>六大核心工程服務</h2>
                <p>以系統整合思維，將原本分散於多間廠商的工程介面收斂為一致標準。</p>
              </div>
              <a class="btn btn-secondary" href="/services/" data-cta="home_all_services">查看服務總覽</a>
            </div>
            {service_cards_html}
          </div>
        </section>

        {single_window_band}

        <section class="section">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>代表工程實績</h2>
                <p>跨足半導體、科技總部、能源企業與大型連鎖商空，以可驗收、可維運的標準交付。</p>
              </div>
              <a class="btn btn-secondary" href="/projects/" data-cta="home_all_projects">檢視工程實績</a>
            </div>
            <div data-carousel-wrap>
              <div class="mobile-pill-tabs" role="tablist" aria-label="快速切換代表案例">
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="true">晶心科技</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">欣欣天然氣</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">東電化 TDK</button>
                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="false">廣明光電</button>
              </div>
              <div class="grid-2 mobile-carousel">
              <a class="project-card" href="/projects/andes-hq/">
                <img class="project-photo" src="/assets/img/projects/andes-hq.webp" alt="晶心科技新竹總部機電與弱電系統整合實景" width="1280" height="800" loading="lazy">
                <h3>晶心科技新竹總部</h3>
                <table class="meta-table">
                  <tr><th>場域規模</th><td class="num">企業總部｜約 1,600 坪（7F–11F）</td></tr>
                  <tr><th>整合範圍</th><td>電氣工程、弱電系統、視聽系統、中央監控</td></tr>
                </table>
                <span class="text-link">檢視案例說明</span>
              </a>
              <a class="project-card" href="/projects/shinhsin-hq/">
                <img class="project-photo" src="/assets/img/projects/shinhsin-hq.webp" alt="欣欣天然氣中和總部辦公空間機電與弱電整合實景" width="1280" height="800" loading="lazy">
                <h3>欣欣天然氣中和總部</h3>
                <table class="meta-table">
                  <tr><th>場域規模</th><td class="num">企業總部｜約 1,500 坪（4F / 8F / 9F）</td></tr>
                  <tr><th>整合範圍</th><td>電氣工程、弱電系統、給排水監控、視聽整合</td></tr>
                </table>
                <span class="text-link">檢視案例說明</span>
              </a>
              <a class="project-card" href="/projects/tdk-hq/">
                <img class="project-photo" src="/assets/img/projects/tdk-hq.webp" alt="東電化 TDK 總部會議室視聽與機弱電整合實景" width="1280" height="800" loading="lazy">
                <h3>東電化（TDK）總部</h3>
                <table class="meta-table">
                  <tr><th>場域規模</th><td class="num">企業總部｜12F–13F</td></tr>
                  <tr><th>整合範圍</th><td>機電工程、弱電系統、會議室視聽顯示整合</td></tr>
                </table>
                <span class="text-link">檢視案例說明</span>
              </a>
              <a class="project-card" href="/projects/quanta-storage/">
                <img class="project-photo" src="/assets/img/projects/quanta-storage.webp" alt="廣明光電林口總部企業資訊機房整合實景" width="1280" height="800" loading="lazy">
                <h3>廣明光電林口總部</h3>
                <table class="meta-table">
                  <tr><th>場域規模</th><td class="num">N+1 機房｜最大負載 75kW</td></tr>
                  <tr><th>整合範圍</th><td>企業資訊機房建置、電氣工程、弱電系統整合</td></tr>
                </table>
                <span class="text-link">檢視案例說明</span>
              </a>
              </div>
              <div class="mobile-swipe-hint">
                <span>點上方標籤或左右滑動切換實績</span>
                <span class="num" data-carousel-counter>1 / 4</span>
              </div>
            </div>
          </div>
        </section>

        <section class="section section-white">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>標準化專案執行流程</h2>
                <p>透過四個明確階段，讓設計意圖、現場施作與竣工文件維持一致標準。</p>
              </div>
            </div>
            <div class="grid-4">
              <div class="service-item">
                <span class="step-num">01</span>
                <h3>需求盤點</h3>
                <p>釐清空間用途、營運限制、工期條件與各系統介面範圍。</p>
              </div>
              <div class="service-item">
                <span class="step-num">02</span>
                <h3>介面整合</h3>
                <p>統整機電、弱電、空調與裝修圖面，界定工種分工與責任。</p>
              </div>
              <div class="service-item">
                <span class="step-num">03</span>
                <h3>施工管理</h3>
                <p>落實現場進度、管線與機櫃工藝品質，協調協力團隊同步施作。</p>
              </div>
              <div class="service-item">
                <span class="step-num">04</span>
                <h3>測試交付</h3>
                <p>完成點位與系統測試、線路標示、竣工圖與維運文件交接。</p>
              </div>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/")

    # 02. 關於寬林（融入「從士林出發，把路走寬」與四大價值）
    render_page(
        path="/about/",
        title="關於寬林｜從士林出發，企業總部機電與弱電系統整合",
        description="認識寬林有限公司：從台北士林出發，專注企業總部與商辦空間機電（MEP）與弱電（ELV）系統整合，以精準、誠信、協作、可維運完成交付。",
        breadcrumbs=[("首頁", "/"), ("關於寬林", "/about/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>從士林出發，把路走寬</h1>
            <p>寬林深耕台北士林超過 10 年，累積超過 300 家企業與商空實戰經驗，專注於企業總部與商辦空間的機電與弱電系統整合，透過需求溝通、專業分工與跨系統介面管理，協助業主、設計公司與總包商有序推進每一項工程。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header"><div><h2>從士林出發，到破千坪企業總部整合夥伴</h2></div></div>
            <div class="grid-3">
              <div class="service-item">
                <span class="step-num">01</span>
                <h3>士林出發・穩健技術根基</h3>
                <p>扎根台北士林，從弱電與機電現場實作累積紮實工法，建立穩定且高向心力的自有工程團隊。</p>
              </div>
              <div class="service-item">
                <span class="step-num">02</span>
                <h3>擴展整合・跨工種介面協調</h3>
                <p>因應企業客戶「不想分開發包」的痛點，從弱電延伸至電力、照明、機房、視聽與空調給排水夥伴協作。</p>
              </div>
              <div class="service-item">
                <span class="step-num">03</span>
                <h3>企業總部・長期可信賴交付</h3>
                <p>聚焦企業總部、商辦與廠辦空間，具備多筆破千坪跨樓層整合實績，以完整測試與竣工文件交付長期維運價值。</p>
              </div>
            </div>
          </div>
        </section>
        {single_window_band}
        <section class="section">
          <div class="container ">
            <div class="section-header"><div><h2>我們的四大核心價值</h2></div></div>
            <div class="grid-4">
              <div class="service-item"><h3>精準</h3><p>進場前精準掌握空間需求、圖面介面與法規規範，落實於配盤、佈線與施工細節。</p></div>
              <div class="service-item"><h3>誠信</h3><p>以誠信為合作基礎，清楚界定工程範圍與責任分工，重視承諾、如期如質完成。</p></div>
              <div class="service-item"><h3>協作</h3><p>與企業窗口、室內設計公司、總包及各工種夥伴緊密協作，降低現場衝突與重工風險。</p></div>
              <div class="service-item"><h3>可維運</h3><p>不只求完工，更講究清楚標示、測試紀錄與竣工圖面，讓企業資訊與總務人員日後輕鬆維運。</p></div>
            </div>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>服務區域與合作對象</h2>
                <p>以台北士林為基地，服務大台北、桃園與新竹科技與商辦核心聚落，專注純 B2B 企業與商業空間工程。</p>
              </div>
            </div>
            <div class="grid-2">
              <div class="service-item">
                <h3>主要服務區域</h3>
                <p>涵蓋<strong>台北市（士林、內湖、南港、信義、中山等商辦區）、新北市（中和、五股、林口、板橋、新店）、桃園市（青埔、龜山、中壢）及新竹縣市（竹科與企業總部聚落）</strong>；多據點連鎖商業空間亦可依專案需求跨區統籌施作。</p>
              </div>
              <div class="service-item">
                <h3>團隊運作與管理模式</h3>
                <p>採「核心技術自建 ＋ 專業協力夥伴整合」分工：由自有核心工程團隊專責跨樓層骨幹、機房機櫃與關鍵系統整合，並依案場規模調度長期合作的機電、空調與給排水協力團隊，由單一窗口統籌進度、品質與竣工文件交付。</p>
              </div>
              <div class="service-item">
                <h3>主要服務對象</h3>
                <p>企業總部業主、行政總務窗口、企業 IT 資訊主管、商業空間室內設計公司及工程總包商。無論是 300 坪以上商辦搬遷、破千坪跨樓層總部新建置或 N+1 企業資訊機房，皆可提供完整整合規劃。</p>
              </div>
              <div class="service-item">
                <h3>承作範圍界線</h3>
                <p>寬林專注於企業總部、商辦空間、廠辦空間、企業資訊機房與連鎖商業空間之機電（MEP）與弱電（ELV）系統整合；不承接一般住宅水電維修或零星居家裝修，確保團隊能量集中於企業專案。</p>
              </div>
            </div>
          </div>
        </section>
        <section class="section">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>公司基本資訊與官方聯絡管道</h2>
                <p>歡迎預約現場勘查，或直接提供空間平面圖討論機電與弱電整合範圍。</p>
              </div>
              <a class="btn btn-primary" href="/contact/" data-cta="about_consult">討論合作需求</a>
            </div>
            <table class="meta-table" style="max-width:720px;">
              <tr><th>公司名稱</th><td>寬林有限公司（KUANLIN）</td></tr>
              <tr><th>統一編號</th><td class="num">23631768</td></tr>
              <tr><th>實戰資歷</th><td>深耕逾 10 年｜累積超過 300 家企業與商空實戰經驗</td></tr>
              <tr><th>服務區域</th><td>台北市、新北市、桃園市、新竹市、新竹縣</td></tr>
              <tr><th>營業時間</th><td class="num">週一至週五 08:30–17:30</td></tr>
              <tr><th>公司地址</th><td><a href="{GOOGLE_MAPS_URL}" target="_blank" rel="noopener" style="text-decoration:underline;">台北市士林區通河街 171 號 1 樓（Google 地圖）</a></td></tr>
              <tr><th>專案窗口</th><td>陳冠璋（專案經理）｜<a href="https://jack.kuanlin.tw/" target="_blank" rel="noopener" style="color:var(--blue);font-weight:600;">開啟數位名片</a></td></tr>
              <tr><th>聯絡電話</th><td class="num"><a href="tel:+886228856669">02-2885-6669</a></td></tr>
              <tr><th>電子信箱</th><td><a href="mailto:jack@kuanlin.tw">jack@kuanlin.tw</a></td></tr>
            </table>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/about/")

    # 03. 整合服務總覽
    render_page(
        path="/services/",
        title="整合服務｜六大核心機電與弱電系統｜寬林有限公司",
        description="完整了解寬林六大核心服務：電氣工程、結構化佈線、企業資訊機房、監視門禁、視聽系統與中央監控整合。",
        breadcrumbs=[("首頁", "/"), ("整合服務", "/services/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>從基礎機電到智慧系統，整合每一個工程介面</h1>
            <p>專注於企業總部、商辦與廠辦空間的機電（MEP）與弱電（ELV）系統整合，提供規劃、施工協調到測試交付的一站式服務。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            {service_cards_html}
          </div>
        </section>
        {single_window_band}
        """,
    )
    indexable_urls.append("/services/")

    # 04–09. 六大核心服務子頁
    services = [
        (
            "/services/electrical/",
            "電氣工程",
            "商辦電氣與機電工程｜電力配電與照明介面｜寬林",
            "企業總部及商辦電氣工程需求釐清、配電系統、照明控制、插座迴路與跨系統介面協調。",
            "電氣工程，支撐企業空間穩定運作",
            "針對企業總部與商辦空間的設備負載，從配電盤容量核算、分區照明控制到茶水間與機房專插迴路，進場前即與裝修及空調團隊對齊圖面介面。",
            [
                ("配電盤與動力負載", "高低壓主幹管線、分電盤體配置、三相負載平衡核算，以及每組迴路清楚編號標示，避免交屋後跳電或查修無門。"),
                ("照明控制與工作站迴路", "開放辦公區分區調光、會議室情境照明、緊急照明合規配置，以及高密度工作站與茶水間獨立專用插座迴路。"),
                ("跨工種電力介面整合", "統籌空調主機用電、給排水動力盤、機房雙迴路與弱電設備供電介面，在封板前消滅漏項與重工風險。"),
            ],
        ),
        (
            "/services/network-cabling/",
            "結構化佈線",
            "結構化佈線｜商辦網路與光纖基礎設施｜寬林",
            "企業商辦網路佈線、光纖骨幹、資訊點位、機櫃理線與測試標示服務。",
            "讓資訊基礎設施，跟上企業擴張節奏",
            "為科技總部與商辦打造高速、可擴充且易於查修的資訊神經網，落實魔鬼氈分束順線、雙端編號標籤與逐點儀器測試報告。",
            [
                ("跨樓層光纖與 Cat.6A 佈線", "規劃跨樓層單模／多模光纖骨幹熔接、Cat.6 / Cat.6A 水平點位與 Wi-Fi AP 天花板預留，支援企業高速傳輸需求。"),
                ("橋架路由與機櫃工藝", "天花板線槽路徑與強電維持安全間距防干擾，機櫃內全數採魔鬼氈整線與分色跳線，確保氣流順暢與視覺秩序。"),
                ("逐點測試與 As-built 交付", "全案資訊點位完成儀器驗證，交付完整測試數據報告與平面點位竣工圖，讓企業 IT 團隊接手零門檻。"),
            ],
        ),
        (
            "/services/it-room/",
            "企業資訊機房",
            "企業資訊機房建置｜機櫃、供電與環控整合｜寬林",
            "企業資訊機房建置，整合機櫃配置、雙迴路供電、接地、UPS、網路佈線與空調環控介面。",
            "企業資訊機房，整合設備與環境介面",
            "針對企業核心伺服器與營運系統，以 N+1 備援思維統籌高架地板、冷熱通道、雙迴路配電、UPS、等電位接地與精密空調環控介面。",
            [
                ("機櫃佈局與冷熱通道", "依據樓板承重與設備發熱量規劃機櫃排列、前後維修動線、冷熱通道區隔，以及高架地板下／上方橋架路由。"),
                ("雙迴路供電與 N+1 UPS", "規劃機房專用配電盤、A/B 雙迴路 PDU、N+1 不斷電系統與機櫃等電位接地工程，單點維護不影響營運。"),
                ("環境監控與安全連動", "整合機房溫濕度感測、空調排水漏水偵測、門禁權限控管與精密空調夥伴介面，異常狀態即時告警。"),
            ],
        ),
        (
            "/services/security/",
            "監視與門禁系統",
            "監視與門禁系統｜企業空間安全介面整合｜寬林",
            "企業商辦影像監控、門禁讀卡管制、對講與出入口安全系統規劃與施工。",
            "以場域動線為核心，規劃出入口與監控",
            "依據企業總部的訪客動線、研發管制區與機房分級權限，整合門禁讀卡、影像監控與大樓消防緊急釋放連動，兼顧安全與空間美感。",
            [
                ("分級門禁與考勤整合", "大廳、辦公區、機房與研發室分級權限管制，配合玻璃門、木門與鋁框門體精密安裝電鎖與讀卡設備。"),
                ("無死角影像監控佈建", "針對出入口、電梯廳、茶水間與關鍵走道精準規劃攝影機視角與逆光補償，整合長天數錄影與權限調閱。"),
                ("消防受信總機連動合規", "於施工前對接大樓消防介面，落實火警時門禁緊急斷電釋放，確保企業空間通過消防安檢。"),
            ],
        ),
        (
            "/services/audiovisual/",
            "視聽系統工程",
            "視聽系統工程｜企業會議室影音與視訊整合｜寬林",
            "企業會議室、簡報室與培訓空間之投影、大型顯示器、擴聲收音與視訊會議系統整合。",
            "打造清晰穩定的企業會議與協作環境",
            "從木作封板前的壁掛結構補強與線槽預埋開始對接，整合大型商用顯示器、視訊會議收音擴聲與桌面線盒，徹底消除會議室雜亂線材。",
            [
                ("大型顯示與投影精密安裝", "會議室大型商用電視壁掛、電動布幕與雷射投影機吊裝，事前與木作確認承重補強與散熱留縫。"),
                ("擴聲、收音與視訊整合", "依會議室空間大小配置陣列麥克風、吸頂喇叭與主流視訊會議主機，確保跨國連線語音清晰無回音。"),
                ("訊號切換與隱藏式走線", "整合會議桌嵌式線盒、無線簡報與矩陣切換控制，所有訊號與電源線完全隱藏於牆體與桌腳內。"),
            ],
        ),
        (
            "/services/bms-monitoring/",
            "中央監控整合",
            "中央監控整合｜電力、設備與環境監控平台｜寬林",
            "整合商辦電力、空調、給排水與機房環境監控平台，集中掌握設備狀態與異常告警。",
            "集中掌握建築設備狀態，提升維運可靠度",
            "將跨樓層分散的電力盤、空調主機、給排水液位與機房環控點位匯整至單一監控介面，讓總務與工務團隊即時掌握運轉狀態。",
            [
                ("電力需量與設備狀態監測", "即時監控各樓層配電盤用電負載、關鍵動力設備與機房 UPS 供電狀態，提前發現異常負載。"),
                ("空調與給排水介面整合", "整合冰水／變頻空調運轉狀態、室內空氣品質與給排水液位訊號，減少人工巡檢盲區。"),
                ("分級告警與歷史趨勢紀錄", "設定異常即時告警通知並留存運轉數據紀錄，協助企業落實預防性維護與節能管理。"),
            ],
        ),
    ]

    service_photos = {
        "/services/electrical/": "/assets/img/projects/jarlly-hq.webp",
        "/services/network-cabling/": "/assets/img/projects/andes-rack.webp",
        "/services/it-room/": "/assets/img/projects/quanta-storage.webp",
        "/services/security/": "/assets/img/services/security-reader.webp",
        "/services/audiovisual/": "/assets/img/services/av-conference.webp",
        "/services/bms-monitoring/": "/assets/img/projects/nitori-retail.webp",
    }

    service_extras = {
        "/services/electrical/": {
            "meta_desc": "台北、新北、桃園、新竹企業總部與商辦電氣工程：高低壓配電盤、照明控制、工作站專插與空調給排水電力介面，單一窗口統籌並附 As-built 竣工圖。",
            "related": [
                ("/projects/andes-hq/", "晶心科技新竹總部（1,600 坪・電氣＋弱電整合）"),
                ("/projects/shinhsin-hq/", "欣欣天然氣中和總部（1,500 坪・跨樓層配電）"),
                ("/guides/office-mep-elv-checklist/", "商辦裝修機電與弱電介面檢核清單"),
            ],
            "faqs": [
                ("商辦裝修前為什麼要先做電力負載核算？", "企業搬遷常新增茶水間高功率電器、影印事務機、機房 UPS 與獨立空調，若未先核算大樓配電盤與三相負載平衡，進駐後極易發生跳電或線徑不足重拉。"),
                ("寬林的電氣工程是否能配合室內設計公司圖面整合？", "可以。寬林會於封板前與室內設計、空調與弱電團隊完成疊圖，統一照明迴路、開關位置、工作站出線盒與空調主機供電介面，減少現場打鑿與追加。"),
                ("完工後會提供配電盤迴路表與竣工圖嗎？", "會。每個分電盤均貼妥清楚的迴路編號標示，並交付整合竣工圖說（As-built）與絕緣電阻等測試紀錄，方便總務與工務長期維運。"),
            ],
        },
        "/services/network-cabling/": {
            "meta_desc": "北北桃竹企業商辦結構化佈線與光纖骨幹工程：Cat.6 / Cat.6A 資訊點位、橋架分槽、魔鬼氈機櫃理線、逐點儀器測試報告與雙端編號標示。",
            "related": [
                ("/projects/cbd-it-room/", "CBD 商辦資訊機房高密度理線工藝"),
                ("/projects/tdk-hq/", "東電化 TDK 總部雙端編號結構化佈線"),
                ("/projects/systex-office/", "精誠資訊辦公空間工作站與面板佈線"),
            ],
            "faqs": [
                ("商辦網路佈線該選 Cat.6 還是 Cat.6A？", "一般辦公區若以 1G 為主可選 Cat.6；但若規劃 Wi-Fi 6E/7 高速無線基地台、跨樓層骨幹或 10G 擴充彈性，建議核心骨幹搭配光纖並於高密度區採用 Cat.6A。"),
                ("為什麼機櫃理線堅持用魔鬼氈而非塑膠束帶？", "塑膠束帶容易過緊壓迫線材絞距影響傳輸效能，日後擴充或查修也需剪斷重綁；魔鬼氈分束順線可保護線材物理特性並讓 IT 人員快速維護。"),
                ("驗收時會交付哪些網路測試文件？", "每一個資訊點位均完成雙端編號標示與儀器測試驗證，並連同機櫃跳線對照表與平面點位竣工圖一併移交給企業 IT 團隊。"),
            ],
        },
        "/services/it-room/": {
            "meta_desc": "企業資訊機房建置專家（台北、新北、桃園、新竹）：機櫃冷熱通道、雙迴路配電、N+1 UPS 不斷電、等電位接地、精密空調協作與環境監控告警。",
            "related": [
                ("/projects/quanta-storage/", "廣明光電林口總部 N+1 機房（75kW）"),
                ("/projects/cbd-it-room/", "CBD 商辦核心網路機房建置"),
                ("/guides/it-room-planning/", "企業資訊機房建置規劃完整指南"),
            ],
            "faqs": [
                ("企業資訊機房建置前最容易忽略哪些條件？", "最常見的是大樓樓板承重限制（UPS 電池櫃與滿載機櫃重量高）、備援發電機或雙迴路市電來源，以及 24 小時機房專用空調的冷媒管路與排水動線。"),
                ("什麼情況需要導入 N+1 UPS 與 A/B 雙迴路？", "只要企業核心 ERP、研發伺服器或總部骨幹無法承受單點斷電停機，就建議採用 N+1 UPS 與機櫃 A/B 雙路 PDU，讓任一組電源維護時系統仍不中斷。"),
                ("寬林如何整合機房精密空調與環控告警？", "寬林以單一窗口協調長期合作的空調專業夥伴，同步規劃機櫃冷熱通道、漏水偵測、溫濕度感測與異常告警平台，避免機電與空調各自施工產生盲區。"),
            ],
        },
        "/services/security/": {
            "meta_desc": "台北、新北、桃園、新竹企業商辦監視與門禁系統整合：分級讀卡門禁、IP 影像監控、對講系統與大樓消防緊急釋放連動，單一窗口施工驗收。",
            "related": [
                ("/projects/teamplus-hq/", "互動資通企業總部大廳門禁與照明整合"),
                ("/projects/nitori-retail/", "大型連鎖商業空間影像監控與門禁整合"),
                ("/guides/office-mep-elv-checklist/", "商辦裝修機電與弱電介面檢核清單"),
            ],
            "faqs": [
                ("商辦門禁系統一定要接大樓消防緊急釋放嗎？", "是的。依商辦安全規範，主要逃生動線與管制門的電磁鎖／陽極鎖須與大樓消防受信總機連動，確保火警觸發時自動釋放門鎖，同時也需預留不斷電備援與緊急壓扣。"),
                ("門禁可以結合既有員工證或考勤系統嗎？", "可以。規劃階段會先確認企業既有的卡片格式（如 Mifare / HID 等）與分區權限需求（大廳、辦公區、機房、主管區），確保新舊系統順利銜接。"),
                ("門禁施工會如何配合玻璃門與木作裝修？", "門禁最大的重工風險在於門框預埋線與門弓器、電鎖開孔位置不一致；寬林會在木作與玻璃隔間進場前完成五金與管路對圖，避免完工後明線外露。"),
            ],
        },
        "/services/audiovisual/": {
            "meta_desc": "企業會議室視聽系統工程（北北桃竹）：大型商用顯示器、投影安裝、陣列麥克風擴聲收音、跨國視訊會議與隱藏式桌面線盒整合交付。",
            "related": [
                ("/projects/tdk-hq/", "東電化 TDK 總部高規格會議室視聽整合"),
                ("/projects/jarlly-hq/", "兆利科技五股總部會議與視聽系統整合"),
                ("/projects/andes-hq/", "晶心科技新竹總部多間會議室視聽整合"),
            ],
            "faqs": [
                ("企業會議室視聽規劃應該在裝修哪個階段介入？", "務必在「木作隔間與天花板封板前」進場對圖，才能預先完成大型顯示器壁掛結構補強、吸頂麥克風／喇叭定位、會議桌地插與隱藏式訊號管路。"),
                ("如何避免跨國視訊會議出現回音或收音不清？", "寬林會依會議室坪數、桌型與牆面材質評估吸頂陣列麥克風、擴聲喇叭配置與 DSP 迴音消除參數，並於交屋前完成實際視訊連線測試。"),
                ("會議室訊號可以兼顧有線簡報與無線投影嗎？", "可以。透過會議桌嵌式線盒與訊號矩陣切換設計，讓同仁與訪客皆可一鍵切換 HDMI / USB-C 或無線投影，桌面乾淨無雜亂線材。"),
            ],
        },
        "/services/bms-monitoring/": {
            "meta_desc": "商辦與企業總部中央監控整合（BMS）：整合電力盤負載、空調運轉、給排水液位與機房溫濕度漏水告警，讓總務與工務單一介面集中維運。",
            "related": [
                ("/projects/andes-hq/", "晶心科技新竹總部跨樓層中央監控整合"),
                ("/projects/shinhsin-hq/", "欣欣天然氣中和總部給排水與設備監控"),
                ("/services/it-room/", "企業資訊機房建置與環控介面"),
            ],
            "faqs": [
                ("中小規模企業總部（300–1,500 坪）也適合做中央監控嗎？", "非常適合。不一定需要大型商場等級的複雜 BA 系統，寬林可依企業實際痛點聚焦在「配電盤負載、機房溫濕度／漏水、UPS 狀態與關鍵空調／給排水告警」，以合理預算大幅降低巡檢與停機風險。"),
                ("中央監控可以即時推送異常通知嗎？", "可以。系統可依異常等級設定告警門檻，當機房超溫、漏水偵測觸發或電力負載異常時即時通知總務與 IT 窗口，並保留歷史紀錄供日後分析。"),
                ("既有的配電盤或空調設備也能納入監控嗎？", "多數具備標準通訊介面（如 Modbus / 乾接點）的電力錶計、UPS、空調與液位開關皆可整合，進場前會由寬林協助盤點各設備點位清冊。"),
            ],
        },
    }

    for s_path, s_name, s_title, s_desc, s_h1, s_lead, s_items in services:
        extra = service_extras[s_path]
        final_desc = extra["meta_desc"]
        cells = "".join(f'<div class="service-item"><h3>{k}</h3><p>{v}</p></div>' for k, v in s_items)
        s_photo = service_photos[s_path]
        rel_links_html = "".join(
            f'<a class="service-item" href="{href}"><h3>{label}</h3><span class="text-link">檢視詳細內容</span></a>'
            for href, label in extra["related"]
        )
        s_faq_html = "".join(
            f'<details class="faq-item"><summary>{q}</summary><div class="faq-body">{a}</div></details>'
            for q, a in extra["faqs"]
        )
        render_page(
            path=s_path,
            title=s_title,
            description=final_desc,
            breadcrumbs=[("首頁", "/"), ("整合服務", "/services/"), (s_name, s_path)],
            extra_schema=[
                {
                    "@context": "https://schema.org",
                    "@type": "Service",
                    "@id": f"{SITE_URL}{s_path}#service",
                    "name": f"寬林有限公司｜{s_name}",
                    "serviceType": s_name,
                    "description": final_desc,
                    "url": f"{SITE_URL}{s_path}",
                    "provider": {"@id": f"{SITE_URL}/#organization"},
                    "areaServed": [
                        {"@type": "City", "name": "台北市"},
                        {"@type": "City", "name": "新北市"},
                        {"@type": "City", "name": "桃園市"},
                        {"@type": "City", "name": "新竹市"},
                        {"@type": "AdministrativeArea", "name": "新竹縣"},
                    ],
                },
                {
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in extra["faqs"]
                    ],
                },
            ],
            body_html=f"""
            <section class="page-head">
              <div class="container service-hero-grid">
                <div class="service-hero-copy">
                  <h1>{s_h1}</h1>
                  <p>{s_lead}</p>
                  <div class="hero-actions">
                    <a class="btn btn-primary" href="/contact/" data-cta="service_hero_{s_name}">討論{s_name}需求</a>
                  </div>
                </div>
                <div class="service-hero-media">
                  <img src="{s_photo}" alt="{s_name}實際工程案例實景" width="1280" height="800">
                </div>
              </div>
            </section>
            <section class="section section-white">
              <div class="container ">
                <div class="section-header"><div><h2>核心施作與整合項目</h2></div></div>
                <div class="grid-3">{cells}</div>
              </div>
            </section>
            <section class="section">
              <div class="container ">
                <div class="section-header">
                  <div>
                    <h2>相關工程實績與規劃指南</h2>
                    <p>參考寬林於台北、新北、桃園、新竹企業總部與商辦之實際交付案例。</p>
                  </div>
                </div>
                <div class="grid-3">{rel_links_html}</div>
              </div>
            </section>
            <section class="section section-white">
              <div class="container ">
                <div class="section-header"><div><h2>{s_name}常見問題</h2></div></div>
                <div class="faq-list">{s_faq_html}</div>
              </div>
            </section>
            <section class="section">
              <div class="container ">
                <div class="section-header">
                  <div>
                    <h2>討論您的{s_name}需求</h2>
                    <p>提供場域類型與預計時程，由寬林窗口協助盤點系統介面與報價範圍。</p>
                  </div>
                  <a class="btn btn-primary" href="/contact/" data-cta="service_{s_name}">提出工程需求</a>
                </div>
              </div>
            </section>
            """,
        )
        indexable_urls.append(s_path)

    # 10. MEP+ELV 整合能力（含空調工程夥伴協作）
    render_page(
        path="/capabilities/",
        title="MEP＋ELV 整合能力與空調工程協作｜寬林有限公司",
        description="寬林以單一窗口整合機電工程、弱電系統與空調、給排水專業夥伴協作，明確界定工程責任與交付標準。",
        breadcrumbs=[("首頁", "/"), ("整合能力", "/capabilities/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>系統可以很多，窗口只要一個</h1>
            <p>商辦專案最耗時的是跨工種溝通。寬林統整機電（MEP）與弱電（ELV）核心工程，並透過專業協力夥伴整合空調與給排水介面，讓設計與施工一致。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header"><div><h2>MEP ＋ ELV 單一窗口整合架構</h2><p>將分散於各工種的圖面、施工排程與測試介面，收斂至單一專案窗口統籌管理。</p></div></div>
            <div style="margin-bottom:36px;">
              {editorial_diagram_svg}
            </div>
            <div class="grid-2">
              <div class="service-item">
                <h3>寬林核心自建與統籌</h3>
                <p>電氣配電、照明控制、結構化佈線、企業資訊機房、監視門禁、視聽系統、中央監控與跨系統圖面介面管理。</p>
              </div>
              <div class="service-item">
                <h3>專業夥伴協作（空調與給排水）</h3>
                <p>空調工程與給排水工程由長期合作之專業夥伴依約執行，寬林負責前置介面協調、進場排程整合與一致的交付品質控管。</p>
              </div>
            </div>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <div class="section-header">
              <div>
                <h2>主要交付成果</h2>
                <p>提供完整、可追溯的工程與系統文件，確保企業營運與後續維運順利銜接。</p>
              </div>
            </div>
            <div class="grid-4">
              <div class="service-item"><h3>工程圖說</h3><p>整合後之平、立、剖面圖與各系統點位配置圖，避免現場誤差。</p></div>
              <div class="service-item"><h3>測試報告</h3><p>各系統功能驗證、網路連線測試與跨系統整合測試結果紀錄。</p></div>
              <div class="service-item"><h3>系統標示</h3><p>配電盤、機櫃、線纜雙端編碼與標籤規則清冊，查修一目了然。</p></div>
              <div class="service-item"><h3>交付文件（As-built）</h3><p>竣工圖說、設備清冊、保固資訊與操作維護指引完整移交。</p></div>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/capabilities/")

    # 11. 適用場域與解決方案
    render_page(
        path="/solutions/",
        title="適用場域與解決方案｜企業總部、商辦與廠辦｜寬林有限公司",
        description="針對企業總部新建置、商辦空間改造、廠辦空間與連鎖商業空間，提供量身規劃的機電與弱電系統整合方案。",
        breadcrumbs=[("首頁", "/"), ("適用場域", "/solutions/")],
        body_html="""
        <section class="page-head">
          <div class="container ">
            <h1>從空間使用需求出發，規劃專屬整合方案</h1>
            <p>不同企業場域對電力負載、網路架構、工期限制與安全等級各有要求，寬林依實際營運情境量身整合。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="grid-2">
              <div class="service-item">
                <h3>企業總部與商辦空間</h3>
                <p>多樓層跨層骨幹、開放辦公區電力與網路、主管會議室視聽整合、分區門禁與整體機電協調。</p>
                <a class="text-link" href="/projects/">檢視企業總部實績</a>
              </div>
              <div class="service-item">
                <h3>企業資訊機房</h3>
                <p>高可靠度機櫃配置、雙迴路供電、UPS 不斷電、接地與環控告警系統建置。</p>
                <a class="text-link" href="/services/it-room/">檢視機房建置服務</a>
              </div>
              <div class="service-item">
                <h3>廠辦與研發空間</h3>
                <p>動力用電、機電監控、高密度結構化佈線與跨樓層分包進度統籌管理。</p>
                <a class="text-link" href="/contact/">討論廠辦專案</a>
              </div>
              <div class="service-item">
                <h3>大型連鎖商業空間</h3>
                <p>標準化快速進場、照明與配電、POS 網路、監視系統與多點位一致品質交付。</p>
                <a class="text-link" href="/contact/">討論商空專案</a>
              </div>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/solutions/")

    # 12. 工程實績總覽
    projects_data = [
        ("andes-hq", "晶心科技新竹總部", "hq,office", "企業總部", "約 1,600 坪・7F–11F", "電氣工程、弱電系統、視聽系統、中央監控", "辦公室 / 晶心科技（52 張）"),
        ("shinhsin-hq", "欣欣天然氣中和總部", "hq,office", "企業總部", "約 1,500 坪・4F / 8F / 9F", "電氣工程、弱電系統、給排水監控、視聽整合", "辦公室 / 欣欣瓦斯（26 張）"),
        ("tdk-hq", "東電化（TDK）總部", "hq,office", "企業總部", "12F–13F", "機電與弱電系統整合建置", "辦公室 / TDK（24 張）"),
        ("jarlly-hq", "兆利科技五股總部", "hq,office,av", "企業總部", "總部空間", "電氣、弱電、視聽與會議系統整合", "辦公室 / 兆利1F（153 張）"),
        ("quanta-storage", "廣明光電林口總部", "hq,it-room", "企業總部／資訊機房", "N+1 機房・最大負載 75kW", "資訊機房建置、電氣工程、弱電系統", "辦公室 / 廣明（15 張）"),
        ("nitori-retail", "大型連鎖商業空間整合（宜得利／壽司郎）", "retail", "商業空間", "多據點門市", "商空配電、弱電網路、監視門禁整合", "商業空間（219 張）"),
        ("systex-office", "精誠資訊企業辦公空間", "hq,office", "商辦空間", "大型資訊企業辦公區", "商辦配電、照明控制、結構化網路佈線", "辦公室 / 精誠（21 張）"),
        ("teamplus-hq", "互動資通企業總部", "hq,office", "企業總部", "企業接待大廳與辦公區", "電氣照明、門禁管制、弱電系統整合", "辦公室 / 互動資通（26 張）"),
        ("settour-hq", "東南旅行社企業總部", "hq,office", "企業總部", "開放式大型總部辦公空間", "工作站電力與網路佈線、明管照明整合", "辦公室 / 東南旅行社（23 張）"),
        ("cbd-it-room", "CBD 商辦資訊機房與結構化佈線", "office,it-room", "商辦空間／資訊機房", "高密度機櫃結構化佈線", "機櫃整線理線、光纖骨幹、點位測試標示", "辦公室 / CBD（46 張）"),
    ]

    project_cards = ""
    for slug, name, cats, space, scale, scope, drive_ref in projects_data:
        link_open = f'<a class="project-card" href="/projects/{slug}/" data-category="{cats}">'
        link_close = '<span class="text-link">檢視案例詳情</span></a>'
        project_cards += f"""
        {link_open}
          <img class="project-photo" src="/assets/img/projects/{slug}.webp" alt="{name} 工程實景" width="1280" height="800" loading="lazy">
          <h3>{name}</h3>
          <table class="meta-table">
            <tr><th>場域類型</th><td>{space}</td></tr>
            <tr><th>規模條件</th><td class="num">{scale}</td></tr>
            <tr><th>服務範圍</th><td>{scope}</td></tr>
          </table>
        {link_close}
        """

    render_page(
        path="/projects/",
        title="工程實績｜企業總部與商辦機電弱電案例｜寬林有限公司",
        description="查看寬林有限公司於企業總部、商辦空間、資訊機房與連鎖商業空間的機電與弱電系統整合實績。",
        breadcrumbs=[("首頁", "/"), ("工程實績", "/projects/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>用工程成果，呈現系統整合能力</h1>
            <p>我們不只展示完工照片，更呈現跨系統介面協調與可驗收、可維運的交付標準。（註：部分專案照片與名稱依客戶授權狀態陸續公開。）</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="filter-bar" role="group" aria-label="案例分類篩選">
              <button class="filter-btn" type="button" data-filter="all" aria-pressed="true">全部實績</button>
              <button class="filter-btn" type="button" data-filter="hq" aria-pressed="false">企業總部</button>
              <button class="filter-btn" type="button" data-filter="it-room" aria-pressed="false">資訊機房</button>
              <button class="filter-btn" type="button" data-filter="av" aria-pressed="false">視聽空間</button>
              <button class="filter-btn" type="button" data-filter="retail" aria-pressed="false">商業空間</button>
            </div>
            <div class="grid-2">
              {project_cards}
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/projects/")

    # 13. 指標案例內頁（晶心科技 & 欣欣天然氣）
    case_details = [
        (
            "/projects/andes-hq/",
            "晶心科技新竹總部",
            "晶心科技新竹總部整合工程｜工程實績｜寬林有限公司",
            "晶心科技新竹總部約 1,600 坪（7F–11F）機電、弱電、視聽與中央監控系統整合案例說明。",
            "約 1,600 坪（7F–11F）",
            "電氣工程、弱電系統、視聽系統、中央監控",
            "跨 5 個樓層的大型科技企業總部建置，需在緊湊工期內同步整合辦公電力、資訊網路骨幹、多間會議室視聽與中央監控介面。",
            "寬林以單一窗口統籌各樓層機弱電施工介面，內部核心團隊專注於跨樓層幹線與系統整合，並分區協調協力團隊同步推進，確保如期測試與驗收交付。",
        ),
        (
            "/projects/shinhsin-hq/",
            "欣欣天然氣中和總部",
            "欣欣天然氣中和總部整合工程｜工程實績｜寬林有限公司",
            "欣欣天然氣中和總部約 1,500 坪（4F/8F/9F）機電、弱電、給排水監控與視聽整合案例說明。",
            "約 1,500 坪（4F / 8F / 9F）",
            "電氣工程、弱電系統、給排水監控、視聽整合",
            "多樓層企業總部空間改造與機弱電整合，需兼顧既有建築設備介面與新設辦公、會議空間的穩定運作需求。",
            "前期完成各樓層平面圖與系統介面核對，明確界定電力、弱電、給排水監控與視聽分工，依階段完成點位測試與竣工文件交付。",
        ),
        (
            "/projects/tdk-hq/",
            "東電化（TDK）總部",
            "東電化（TDK）總部機電弱電整合｜工程實績｜寬林有限公司",
            "東電化（TDK）總部 12F–13F 辦公空間機電工程、結構化佈線與會議室視聽系統整合案例。",
            "企業總部｜12F–13F",
            "機電工程、弱電系統、會議室視聽顯示整合",
            "跨樓層外商企業總部建置，需在裝修工期內精準對接天花板照明迴路、工作站電力與高規格視訊會議室視聽設備。",
            "寬林於圖面階段同步整合機電、弱電與視聽點位，統一進場排程並完成大型顯示器壁掛、訊號整合與全室點位測試交付。",
        ),
        (
            "/projects/jarlly-hq/",
            "兆利科技五股總部",
            "兆利科技五股總部整合工程｜工程實績｜寬林有限公司",
            "兆利科技五股總部電氣配電、弱電網路、視聽與會議系統整合工程實績。",
            "企業總部空間",
            "電氣工程、弱電系統、視聽與會議系統整合",
            "科技製造業總部辦公與會議空間整體改造，涉及隔間配管、洗孔、照明配電與多系統弱電同步施作。",
            "由單一窗口統籌現場各階段配管與線路佈建，配合裝修細清節點完成系統測試與操作交接，降低跨工種協調成本。",
        ),
        (
            "/projects/quanta-storage/",
            "廣明光電林口總部",
            "廣明光電林口總部企業資訊機房建置（N+1・75kW）｜寬林有限公司",
            "廣明光電林口總部企業資訊機房建置，採 N+1 設計策略、最大負載 75kW，整合電氣與弱電系統。",
            "企業總部｜N+1 機房・最大負載 75kW",
            "企業資訊機房建置、電氣工程、弱電系統整合",
            "高可靠度企業核心機房建置需求，需嚴格控管雙迴路供電、最大 75kW 負載分配、接地與機房環控介面。",
            "依 N+1 冗餘設計原則完成機櫃配置、電力盤與 UPS 介面整合、結構化佈線與環境監測測試，確保企業核心系統穩定運作。",
        ),
        (
            "/projects/nitori-retail/",
            "大型連鎖商業空間整合（宜得利／壽司郎）",
            "大型連鎖商業空間機電弱電整合｜工程實績｜寬林有限公司",
            "宜得利家居、壽司郎等大型連鎖商業空間之商空配電、照明、弱電網路與監視門禁系統整合實績。",
            "大型連鎖商業空間｜多據點門市",
            "商空配電與照明、弱電網路、監視門禁整合",
            "連鎖零售與餐飲商空對開幕工期要求極高，需在有限時間內完成大面積照明軌道、收銀 POS 網路與全場影像監控。",
            "建立標準化商空進場與施工檢核流程，配合總包與裝修團隊高效率施作，確保各據點如期開幕並維持一致的維運品質。",
        ),
        (
            "/projects/systex-office/",
            "精誠資訊企業辦公空間",
            "精誠資訊企業辦公空間機電弱電整合｜工程實績｜寬林有限公司",
            "精誠資訊現代化開放辦公空間之工作站配電、LED 照明與企業結構化網路佈線整合實績。",
            "大型資訊企業辦公空間",
            "商辦配電、LED 照明迴路、結構化網路佈線",
            "資訊科技企業對大量工作站的電力負載平衡與高速網路點位穩定度要求嚴格，同時須配合簡潔現代的開放式辦公裝修美感。",
            "寬林統一規劃天花板照明與工作站電力、網路出線介面，完成逐點測試、編號標示與竣工文件交付，確保團隊進駐即用。",
        ),
        (
            "/projects/teamplus-hq/",
            "互動資通企業總部",
            "互動資通企業總部機電與弱電整合｜工程實績｜寬林有限公司",
            "互動資通企業總部接待大廳與辦公空間之照明控制、門禁管制與弱電系統整合案例。",
            "企業總部｜接待大廳與辦公區",
            "電氣與照明控制、門禁管制、弱電系統整合",
            "科技品牌總部大廳兼具企業門面照明質感與分區門禁安全需求，需與室內設計團隊精密對接燈帶、線性燈與門禁出入口介面。",
            "於施工前完成設計圖面與機弱電點位疊圖確認，精準配合裝修進度完成照明、門禁與辦公區弱電整合測試交付。",
        ),
        (
            "/projects/settour-hq/",
            "東南旅行社企業總部",
            "東南旅行社企業總部商辦機弱電整合｜工程實績｜寬林有限公司",
            "東南旅行社開放式大型總部辦公空間之工作站供電、網路結構化佈線與懸吊照明整合案例。",
            "大型企業總部辦公樓層",
            "工作站配電、結構化網路佈線、明管與照明整合",
            "高密度客服與業務辦公樓層需同時滿足大量電腦工作站電力與語音數據點位，且採裸頂暗色天花板設計，管線走線美觀度極為關鍵。",
            "以工整橋架與對齊管線工法處理裸頂空間，同步完成懸吊線性照明、工作站供電與網路點位測試標示，兼顧機能與視覺秩序。",
        ),
        (
            "/projects/cbd-it-room/",
            "CBD 商辦資訊機房與結構化佈線",
            "CBD 商辦資訊機房與高密度結構化佈線｜工程實績｜寬林有限公司",
            "CBD 商辦大樓資訊機房機櫃建置、高密度結構化佈線理線工藝、魔鬼氈束線與點位測試案例。",
            "商辦大樓｜企業資訊機房",
            "資訊機房機櫃、結構化佈線理線、測試與標示",
            "商辦核心網路機櫃承載全樓層資訊傳輸，若理線雜亂將導致散熱不良與後續 IT 查修困難。",
            "寬林落實高標準機櫃整線工藝，全數採用魔鬼氈分束順線與雙端編號標示，並交付完整測試報告，讓企業 IT 維運一目了然。",
        ),
    ]
    case_galleries = {
        "/projects/andes-hq/": [
            ("/assets/img/projects/andes-rack.webp", "結構化佈線機櫃實景：紅白跳線整齊理線與編號標示"),
            ("/assets/img/projects/andes-office.webp", "開放辦公區完工實景：工作站電力、網路與 LED 照明整合"),
        ],
        "/projects/shinhsin-hq/": [
            ("/assets/img/projects/shinhsin-cabinet.webp", "弱電與電信機櫃實景：交換器、光纖收容箱與 110 語音模組整齊理線"),
            ("/assets/img/projects/shinhsin-hq.webp", "開放辦公區完工實景：工作站配電、網路與天花板照明交付"),
        ],
        "/projects/tdk-hq/": [
            ("/assets/img/projects/tdk-cabling.webp", "結構化佈線標示工藝：13A001–13A120 雙端清晰編號與理線架配置"),
            ("/assets/img/projects/tdk-hq.webp", "總部會議室完工實景：大型商用顯示器壁掛與視聽系統整合"),
        ],
        "/projects/jarlly-hq/": [
            ("/assets/img/projects/jarlly-roughin.webp", "施工階段紀錄：隔間配電箱配置與強弱電線路同步預埋"),
            ("/assets/img/projects/jarlly-office.webp", "全室完工實景：辦公工作站、照明與空調天花板整合交付"),
        ],
        "/projects/systex-office/": [
            ("/assets/img/projects/systex-panel.webp", "資訊面板與理線工藝：T026–T166 明確點位編號與工整順線"),
            ("/assets/img/projects/systex-office.webp", "開放辦公區完工實景：工作站電力、網路與 LED 平板燈整合"),
        ],
        "/projects/teamplus-hq/": [
            ("/assets/img/projects/teamplus-office.webp", "開放辦公樓層完工實景：桌面電力資訊盒、照明與空調介面整合"),
            ("/assets/img/projects/teamplus-hq.webp", "企業總部接待大廳：形象牆燈帶、線性照明與門禁出入口整合"),
        ],
    }

    for c_path, c_name, c_title, c_desc, c_scale, c_scope, c_bg, c_sol in case_details:
        gallery_html = ""
        if c_path in case_galleries:
            figs = "".join(
                f'<figure class="gallery-figure" data-zoom-src="{src}" data-zoom-caption="{cap}">'
                f'<img src="{src}" alt="{cap}" width="960" height="600" loading="lazy">'
                f'<figcaption>{cap}（點擊放大）</figcaption></figure>'
                for src, cap in case_galleries[c_path]
            )
            gallery_html = f"""
                <div style="margin-top:44px;" data-reveal>
                  <h2 style="font-size:20px;margin:0 0 6px;">現場工藝與完工實景圖組</h2>
                  <p style="margin:0;font-size:14px;color:var(--muted);">點擊任一照片可放大檢視現場施工與交付細節。</p>
                  <div class="gallery-grid">{figs}</div>
                </div>"""
        slug_id = c_path.strip('/').split('/')[-1]
        today_iso = date.today().isoformat()
        render_page(
            path=c_path,
            title=c_title,
            description=c_desc,
            og_image=f"/assets/img/projects/{slug_id}.webp",
            og_type="article",
            breadcrumbs=[("首頁", "/"), ("工程實績", "/projects/"), (c_name, c_path)],
            extra_schema=[{
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": c_title,
                "description": c_desc,
                "inLanguage": "zh-Hant",
                "mainEntityOfPage": f"{SITE_URL}{c_path}",
                "datePublished": "2026-12-15",
                "dateModified": today_iso,
                "image": f"{SITE_URL}/assets/img/projects/{slug_id}.webp",
                "author": {"@id": f"{SITE_URL}/#organization"},
                "publisher": {"@id": f"{SITE_URL}/#organization"},
            }],
            body_html=f"""
            <section class="page-head">
              <div class="container ">
                <h1>{c_name}</h1>
                <p>{c_desc}</p>
              </div>
            </section>
            <section class="section section-white">
              <div class="container ">
                <div style="margin-bottom:28px;">
                  <img class="project-photo-hero" src="/assets/img/projects/{c_path.strip('/').split('/')[-1]}.webp" alt="{c_name} 完工實景" width="1280" height="720">
                </div>
                <div class="spec-bar" style="margin-bottom:36px;">
                  <div class="spec-bar-item"><span>專案名稱</span><strong>{c_name}</strong></div>
                  <div class="spec-bar-item"><span>空間規模</span><strong class="num">{c_scale}</strong></div>
                  <div class="spec-bar-item"><span>整合窗口</span><strong>寬林單一窗口統籌</strong></div>
                  <div class="spec-bar-item"><span>交付標準</span><strong>測試報告 ＋ As-built 竣工圖</strong></div>
                </div>
                <div class="grid-2" style="margin-bottom:44px;">
                  <div class="service-item">
                    <h3>專案背景與介面挑戰</h3>
                    <p>{c_bg}</p>
                    <table class="meta-table" style="margin-top:12px;">
                      <tr><th>整合範圍</th><td>{c_scope}</td></tr>
                    </table>
                  </div>
                  <div class="service-item">
                    <h3>系統整合方式與成果</h3>
                    <p>{c_sol}</p>
                  </div>
                </div>
                <div>
                  <h2 style="font-size:20px;margin:0 0 8px;">專案整合交付流程</h2>
                  <div class="flow-strip">
                    <div class="flow-node"><span>01</span>需求盤點</div>
                    <div class="flow-node"><span>02</span>圖面整合</div>
                    <div class="flow-node"><span>03</span>介面協調</div>
                    <div class="flow-node"><span>04</span>分區施工</div>
                    <div class="flow-node"><span>05</span>測試驗收</div>
                    <div class="flow-node"><span>06</span>文件交付</div>
                  </div>
                </div>
                {gallery_html}
              </div>
            </section>
            <section class="section">
              <div class="container">
                <div class="section-header"><div><h2>驗收與可維運交付標準</h2></div></div>
                <div class="grid-3">
                  <div class="service-item"><h3>系統穩定運作</h3><p>各機電與弱電系統完成整合測試，投入營運後穩定支撐企業日常使用需求。</p></div>
                  <div class="service-item"><h3>標示清楚完善</h3><p>機櫃、配電盤、管線與端點皆依規範標示編號，大幅降低日後查修成本。</p></div>
                  <div class="service-item"><h3>完整測試與竣工文件</h3><p>交付系統測試紀錄、點位清冊與竣工圖說（As-built），作為後續維運依據。</p></div>
                </div>
              </div>
            </section>
            <section class="section">
              <div class="container ">
                <div class="section-header">
                  <div>
                    <h2>有類似的企業總部或商辦專案？</h2>
                    <p>歡迎與我們分享您的空間坪數與預計時程，討論整合規劃方向。</p>
                  </div>
                  <div style="display:flex;gap:12px;flex-wrap:wrap;">
                    <a class="btn btn-primary" href="/contact/" data-cta="case_consult">討論類似專案</a>
                    <a class="btn btn-secondary" href="/projects/">返回工程實績</a>
                  </div>
                </div>
              </div>
            </section>
            """,
        )
        indexable_urls.append(c_path)

    # 14. 常見問題 FAQ
    faqs = [
        ("寬林主要承接哪些類型的工程專案？", "我們專注於企業總部、商辦空間、廠辦空間、企業資訊機房與連鎖商業空間的機電（MEP）與弱電（ELV）系統整合；目前不以一般住宅裝修或零星居家維修為主。"),
        ("找寬林整合機電與弱電，跟分開發包有什麼差別？", "分開發包時，業主或設計公司必須同時對接水電、網路、門禁、視聽與空調等多組廠商，容易產生圖面落差與責任灰色地帶。由寬林擔任單一窗口，可在進場前統一釐清介面、同步排程，大幅降低重工與工期延誤風險。"),
        ("寬林是否也有承作空調與給排水工程？", "空調與給排水工程由寬林長期合作的專業協力夥伴依約執行，並由寬林統籌前置介面協調、現場進度對接與整體交付品質。"),
        ("專案諮詢與報價需要準備哪些資料？", "若已有空間平面圖、預計坪數、使用人數、大致系統需求（如機房、會議室數量）與預計進場／完工時間，將有助於我們快速釐清範圍；若仍在初期評估階段，也可先透過表單預約需求討論。"),
        ("完工後會提供哪些測試與文件交付？", "依專案約定完成各系統點位測試、線路編號標示、設備操作說明與竣工圖面整理，方便企業內部資訊或總務人員後續維運。"),
    ]
    faq_html = "".join(
        f'<details class="faq-item"><summary>{q}</summary><div class="faq-body">{a}</div></details>'
        for q, a in faqs
    )
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    render_page(
        path="/faq/",
        title="常見問題｜商辦機電與弱電工程合作諮詢｜寬林有限公司",
        description="了解商辦機電與弱電系統整合的承接範圍、單一窗口分工、空調協作、報價準備資料與完工交付流程。",
        breadcrumbs=[("首頁", "/"), ("常見問題", "/faq/")],
        extra_schema=[faq_schema],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>工程合作前，先釐清關鍵問題</h1>
            <p>整理企業業主、行政總務、IT 主管與設計公司在專案啟動前最常詢問的合作細節。</p>
          </div>
        </section>
        <section class="section">
          <div class="container ">
            <div class="faq-list">{faq_html}</div>
            <div style="margin-top:40px;">
              <a class="btn btn-primary" href="/contact/" data-cta="faq_consult">提出其他專案問題</a>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/faq/")

    # 15. 聯絡諮詢
    render_page(
        path="/contact/",
        title="聯絡寬林｜企業機電與弱電工程專案諮詢",
        description="提出企業總部、商辦空間或企業資訊機房的機電與弱電工程需求，與寬林有限公司討論專案範圍與合作方向。",
        breadcrumbs=[("首頁", "/"), ("聯絡諮詢", "/contact/")],
        body_html="""
        <section class="page-head">
          <div class="container ">
            <h1>從一場需求討論，開始工程合作</h1>
            <p>填寫基本空間資訊與預計需求，由寬林專案窗口協助釐清系統介面與後續報價方向。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="grid-2">
              <div class="service-item">
                <h3>專案需求諮詢表單</h3>
                <form class="form-grid" action="/api/contact" method="post" data-contact-form novalidate>
                  <div style="position:absolute;left:-9999px;opacity:0;pointer-events:none;" aria-hidden="true">
                    <label for="website_url">請勿填寫此欄</label>
                    <input id="website_url" name="website_url" type="text" tabindex="-1" autocomplete="off">
                  </div>
                  <div class="field">
                    <label for="company">公司名稱<span class="req">*</span></label>
                    <input id="company" name="company" type="text" required autocomplete="organization">
                  </div>
                  <div class="field">
                    <label for="contact">聯絡人姓名<span class="req">*</span></label>
                    <input id="contact" name="contact" type="text" required autocomplete="name">
                  </div>
                  <div class="field">
                    <label for="email">電子信箱<span class="req">*</span></label>
                    <input id="email" name="email" type="email" required autocomplete="email">
                  </div>
                  <div class="field">
                    <label for="phone">聯絡電話（選填）</label>
                    <input id="phone" name="phone" type="tel" autocomplete="tel">
                  </div>
                  <div class="field">
                    <label for="space_type">場域類型<span class="req">*</span></label>
                    <select id="space_type" name="space_type" required>
                      <option value="">請選擇場域類型</option>
                      <option value="企業總部">企業總部</option>
                      <option value="商辦空間">商辦空間</option>
                      <option value="廠辦空間">廠辦空間</option>
                      <option value="企業資訊機房">企業資訊機房</option>
                      <option value="連鎖商業空間">連鎖商業空間</option>
                      <option value="其他企業空間">其他企業空間</option>
                    </select>
                  </div>
                  <div class="field">
                    <label for="timeline">預計時程／坪數（選填）</label>
                    <input id="timeline" name="timeline" type="text" placeholder="例如：約 300 坪，預計 Q2 進場">
                  </div>
                  <div class="field field-full">
                    <label>預計整合項目（可複選）</label>
                    <div class="check-group">
                      <label class="check-label"><input type="checkbox" name="systems" value="電氣工程"> 電氣工程</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="結構化佈線"> 結構化佈線</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="資訊機房"> 資訊機房</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="監視門禁"> 監視門禁</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="視聽系統"> 視聽系統</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="中央監控"> 中央監控</label>
                      <label class="check-label"><input type="checkbox" name="systems" value="空調協作"> 空調協作</label>
                    </div>
                  </div>
                  <div class="field field-full">
                    <label for="message">專案需求簡述<span class="req">*</span></label>
                    <textarea id="message" name="message" rows="4" required placeholder="請簡述空間現況、預計整合的系統或需要討論的重點（初期請勿於此貼上機密圖說連結）。"></textarea>
                  </div>
                  <div class="field field-full">
                    <label class="check-label">
                      <input type="checkbox" name="consent" required>
                      我已閱讀並同意寬林有限公司依<a href="/privacy/" style="text-decoration:underline;">隱私政策</a>，於專案諮詢聯繫目的內使用本人填寫之聯絡資料。
                    </label>
                  </div>
                  <div class="field field-full">
                    <div class="form-status" role="status" aria-live="polite" data-form-status></div>
                  </div>
                  <div class="field field-full">
                    <button class="btn btn-primary" type="submit">送出專案需求</button>
                  </div>
                </form>
              </div>
              <div class="cell panel">
                <h3>直接聯繫專案經理 陳冠璋</h3>
                <p style="color:var(--ink-secondary);margin-top:0;">您可以直接開啟陳冠璋的數位名片，一鍵複製電話、加入 LINE 或直接將聯絡資訊存入手機通訊錄。</p>
                <div style="margin:18px 0 24px;">
                  <a class="btn btn-primary" href="https://jack.kuanlin.tw/" target="_blank" rel="noopener" data-contact-method="digital_card">開啟陳冠璋數位名片（jack.kuanlin.tw）</a>
                </div>
                <table class="meta-table">
                  <tr><th>專案窗口</th><td>陳冠璋（專案經理）</td></tr>
                  <tr><th>公司電話</th><td class="num"><a href="tel:+886228856669" data-contact-method="phone">02-2885-6669</a></td></tr>
                  <tr><th>聯絡手機</th><td class="num"><a href="tel:+886928055351" data-contact-method="mobile">0928-055-351</a></td></tr>
                  <tr><th>傳真號碼</th><td class="num">02-2885-5567</td></tr>
                  <tr><th>電子信箱</th><td><a href="mailto:jack@kuanlin.tw" data-contact-method="email">jack@kuanlin.tw</a></td></tr>
                  <tr><th>LINE ID</th><td><a href="https://line.me/ti/p/~jack832552" target="_blank" rel="noopener" data-contact-method="line">jack832552</a></td></tr>
                  <tr><th>公司地址</th><td>台北市士林區通河街 171 號 1 樓</td></tr>
                </table>
              </div>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/contact/")

    # 17–19. B2B SEO / GEO 專業工程指南總覽與深度指南頁
    today_iso = date.today().isoformat()
    render_page(
        path="/guides/",
        title="商辦機電與資訊機房工程規劃指南｜寬林有限公司",
        description="彙整企業總部搬遷、商辦裝修機電（MEP）與弱電（ELV）介面檢核清單，以及企業資訊機房 N+1 UPS、配電與環控規劃實務指南，服務台北、新北、桃園、新竹。",
        breadcrumbs=[("首頁", "/"), ("工程指南", "/guides/")],
        extra_schema=[{
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": "寬林企業機電與弱電工程規劃指南",
            "description": "企業總部、商辦空間與資訊機房建置前的實務規劃與介面檢核指南。",
            "url": f"{SITE_URL}/guides/",
            "inLanguage": "zh-Hant",
            "publisher": {"@id": f"{SITE_URL}/#organization"},
        }],
        body_html="""
        <section class="page-head">
          <div class="container">
            <h1>企業商辦與資訊機房：實務工程規劃指南</h1>
            <p>彙整寬林超過 10 年、300+ 家企業場域實戰經驗，協助企業總務、IT 主管與設計公司在進場前釐清機電（MEP）與弱電（ELV）關鍵介面，降低重工與工期延誤風險。</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container">
            <div class="grid-2">
              <a class="service-item" href="/guides/office-mep-elv-checklist/">
                <span class="step-num">GUIDE 01</span>
                <h3>企業總部與商辦搬遷：機電與弱電工程介面檢核清單</h3>
                <p>完整涵蓋分開發包 vs. 單一窗口比較、進場前／施工中／驗收三階段檢核表、電力負載、Cat.6A 光纖骨幹、門禁消防連動與會議室視聽預埋重點。</p>
                <span class="text-link">閱讀商辦檢核清單</span>
              </a>
              <a class="service-item" href="/guides/it-room-planning/">
                <span class="step-num">GUIDE 02</span>
                <h3>企業資訊機房建置規劃指南：機櫃、UPS、接地與空調介面</h3>
                <p>解析 10–75kW 企業伺服器機房建置標準：樓板承重與冷熱通道、雙迴路配電與 N+1 UPS 冗餘配置表、等電位接地、魔鬼氈理線與精密空調環控告警。</p>
                <span class="text-link">閱讀機房建置指南</span>
              </a>
            </div>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <div class="section-header">
              <div>
                <h2>需要針對您的空間平面圖做前置介面盤點？</h2>
                <p>服務範圍涵蓋台北市、新北市、桃園市、新竹縣市，歡迎提供空間坪數與預計時程。</p>
              </div>
              <a class="btn btn-primary" href="/contact/" data-cta="guides_hub_consult">預約專案需求討論</a>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/guides/")

    guides = [
        (
            "/guides/office-mep-elv-checklist/",
            "商辦機弱電檢核清單",
            "企業總部與商辦搬遷：機電與弱電工程介面檢核清單",
            "商辦裝修機電與弱電工程檢核清單｜企業搬遷統包指南｜寬林有限公司",
            "台北、新北、桃園、新竹企業承租商辦或新建置總部必看：電力配電、Cat.6A 結構化佈線、門禁消防連動、會議室視聽、空調介面檢核表與驗收交付標準。",
            "企業商辦裝修最常見的延期與追加預算，超過七成來自「水電、網路、門禁、視聽、空調」分開發包造成的圖面衝突。進場前由單一窗口完成疊圖、明確界定強弱電與空調分工，並於完工時要求逐點測試報告與 As-built 竣工圖，是確保如期進駐的核心關鍵。",
            [
                ("一、進場前先確認「單一窗口」與圖面介面", "多數商辦延期都源於水電、網路、門禁、視聽與空調分開發包，導致天花板橋架打架、會議室漏留線槽或電盤容量不足。進場前應由整合廠商統一核對燈迴、插座、弱電與空調圖面，將所有出線口、穿樑套管與牆體補強一次定案。"),
                ("二、電力負載核算與高功率專用迴路", "除了工作站插座與分區照明迴路，務必提前盤點茶水間瞬熱飲水機／咖啡機／微波爐、事務機專插、資訊機房雙迴路與 UPS 負載，並確認大樓既有總契約容量與三相負載平衡，避免交屋後跳電重拉。"),
                ("三、結構化佈線、光纖骨幹與 Wi-Fi AP 預留", "多樓層企業總部應規劃單模／多模光纖骨幹連接各樓層弱電箱，水平點位依傳輸需求選用 Cat.6 或 Cat.6A，天花板內強電與弱電橋架維持安全間距防干擾，並預留吸頂 Wi-Fi AP 供電與網路點位。"),
                ("四、門禁、大樓消防連動與視聽預埋細節", "主要出入口與管制門電磁鎖須與大樓消防受信總機完成緊急釋放連動；會議室則應於木作封板前確認大型商用顯示器壁掛結構補強、會議桌地插線盒、吸頂麥克風與擴聲喇叭管路。"),
            ],
            """
            <div style="margin-top:40px;">
              <h2 style="font-size:20px;margin:0 0 12px;">分開發包 vs. 寬林單一窗口整合比較</h2>
              <div class="table-scroll">
              <table class="meta-table meta-table-compare">
                <tr><th>比較項目</th><td><strong>傳統分開發包（多家廠商）</strong></td><td><strong>寬林單一窗口（MEP＋ELV 整合）</strong></td></tr>
                <tr><th>圖面介面協調</th><td>水電、弱電、視聽、空調各自繪圖，封板前才發現衝突</td><td>進場前統一疊圖核對，先消滅管線打架與漏項</td></tr>
                <tr><th>施工進度與責任</th><td>工期延誤易互推責任，業主與設計師溝通成本高</td><td>單一專案窗口統籌排程，明確界定分工與驗收節點</td></tr>
                <tr><th>機櫃與盤體工藝</th><td>各系統各自拉線，機櫃雜亂且缺少統一編號</td><td>魔鬼氈分束理線、配電盤與弱電雙端一致編碼標示</td></tr>
                <tr><th>竣工文件與維運</th><td>文件分散零碎，日後查修找不到原始負責廠商</td><td>完整交付點位測試報告、清冊與 As-built 竣工圖說</td></tr>
              </table>
              </div>
            </div>
            <div style="margin-top:36px;">
              <h2 style="font-size:20px;margin:0 0 12px;">商辦工程三階段關鍵檢核點</h2>
              <table class="meta-table">
                <tr><th>階段 1｜進場前對圖</th><td>確認大樓總電力容量、弱電電信引進管、消防連動介面、各系統預算邊界與封板時程。</td></tr>
                <tr><th>階段 2｜粗配管與預埋</th><td>強弱電分槽間距檢核、會議室壁掛補強與桌盒地插定位、機櫃接地線與門框預埋線確認。</td></tr>
                <tr><th>階段 3｜測試與驗收交付</th><td>配電盤迴路標示與絕緣測試、網路點位逐點儀器測試報告、門禁消防釋放實測、As-built 竣工圖移交。</td></tr>
              </table>
            </div>
            """,
            [
                ("企業商辦裝修的機電與弱電工程通常需要多久工期？", "依空間坪數與系統複雜度而定：一般 100–300 坪商辦機弱電配合裝修工期約 4–8 週；若為 1,000 坪以上跨樓層企業總部（含機房與多間視聽會議室），建議於預計進駐前 3–5 個月即啟動機弱電整合規劃。"),
                ("還沒找室內設計公司之前，就可以先找寬林評估嗎？", "可以，且非常建議。在確認租賃或剛取得空屋平面圖時，先由寬林協助檢視大樓電力容量、空調條件與機房位置，可避免承租後才發現電力或承重不足導致額外高額增設費用。"),
                ("寬林可以配合企業既有的室內設計公司或總包商合作嗎？", "可以。寬林長期與商空室內設計公司及工程總包商協作，能直接對接設計圖面，專責機電、弱電與空調夥伴介面整合，大幅減輕業主與設計師的工務負擔。"),
            ],
            [
                ("/projects/andes-hq/", "晶心科技新竹總部（1,600 坪跨 5 樓層整合）"),
                ("/projects/shinhsin-hq/", "欣欣天然氣中和總部（1,500 坪機弱電整合）"),
                ("/services/electrical/", "電氣工程整合服務"),
            ],
        ),
        (
            "/guides/it-room-planning/",
            "企業機房建置指南",
            "企業資訊機房建置規劃指南：機櫃、UPS、接地與空調介面",
            "企業資訊機房建置規劃指南｜配電、N+1 UPS 與環控規格｜寬林有限公司",
            "規劃企業伺服器機房的完整實務指南：樓板承重、冷熱通道、雙迴路配電、N+1 UPS 不斷電系統（10kW–75kW）、等電位接地、精密空調與環控告警介面。",
            "穩定運作的企業資訊機房不只是買機櫃與 UPS，而是「電力冗餘（雙迴路／N+1）、冷熱通道氣流、等電位接地、結構化理線與 24 小時環控告警」五大介面的系統整合。建置前先核算總負載 kW 數與樓板承重，才能確保單點設備維護時企業核心營運零中斷。",
            [
                ("一、空間承重、高架地板與冷熱通道動線", "確認大樓樓板活載重限制（滿載伺服器機櫃與 UPS 電池櫃重量極高），規劃合理的機櫃前後維修通道（建議前 120cm、後 90cm 以上）與冷熱通道區隔，並依線材量設計高架地板下或上方橋架路由。"),
                ("二、雙迴路配電、N+1 UPS 與負載核算", "依伺服器與網路設備總負載（中大型企業常見 30kW–75kW）規劃專屬機房配電盤、A/B 雙迴路 PDU 與 N+1 不斷電系統，並預留未來 3–5 年擴充餘裕，確保單一迴路或模組維護時不中斷供電。"),
                ("三、等電位接地工程與高密度結構化理線", "落實機櫃、高架地板支架與電力設備的等電位接地，降低雜訊干擾與靜電風險；機櫃內全數採魔鬼氈分束理線、分色跳線與雙端編號標示，維持氣流順暢並大幅縮短 IT 查修時間。"),
                ("四、機房專用空調、漏水偵測與環控告警", "協調空調專業夥伴規劃 24 小時機房專用精密空調與主備機輪替切換，並整合溫濕度感測、空調排水盤漏水偵測、門禁權限控管與 UPS 狀態至中央監控平台，異常即時推播告警。"),
            ],
            """
            <div style="margin-top:40px;">
              <h2 style="font-size:20px;margin:0 0 12px;">企業資訊機房規模與架構配置參考表</h2>
              <div class="table-scroll">
              <table class="meta-table meta-table-compare">
                <tr><th>規劃項目</th><td><strong>中小型商辦機房（約 10–30kW）</strong></td><td><strong>企業總部核心機房（約 30–75kW）</strong></td></tr>
                <tr><th>供電與 UPS 策略</th><td>機房專用獨立配電盤 ＋ 單組在線式 UPS（預留旁路）</td><td>A/B 雙迴路供電 ＋ N+1 模組化 UPS ＋ 雙路 PDU</td></tr>
                <tr><th>機櫃與氣流配置</th><td>2–6 座標準 42U 機櫃，重視前後散熱動線與盲板封閉</td><td>高密度機櫃群、明確冷熱通道區隔與高架地板下送風</td></tr>
                <tr><th>網路骨幹佈線</th><td>Cat.6A 水平匯聚 ＋ 樓層多模光纖骨幹</td><td>跨樓層雙路由光纖骨幹 ＋ 高密度魔鬼氈理線架</td></tr>
                <tr><th>空調與環境監控</th><td>獨立分離式／機房空調（1 主 1 備）＋ 溫濕度與漏水告警</td><td>精密空調 N+1 備援 ＋ 整合電力／UPS／門禁中央監控</td></tr>
              </table>
              </div>
            </div>
            """,
            [
                ("企業資訊機房的 UPS 與配電容量該怎麼估算？", "先統計所有伺服器、儲存設備與核心交換器的銘牌瓦數與實際運作負載，再乘上未來 3–5 年約 30%–50% 的擴充餘裕，並搭配所需不斷電支撐時間（如 15–30 分鐘或銜接大樓發電機時間）來決定 UPS 容量與電池組配置。"),
                ("一般商辦大樓的中央空調可以拿來吹機房嗎？", "不行。商辦大樓中央空調通常於下班與假日關閉，且出風濕度未經機房精密控制；企業機房必須規劃 24 小時獨立空調（建議至少 1 主 1 備自動輪替），並加裝漏水偵測繩防護。"),
                ("寬林有實際建置過高負載企業總部機房的案例嗎？", "有。例如廣明光電林口總部企業資訊機房即採用 N+1 冗餘設計策略、最大負載達 75kW；另於 CBD 商辦與多家科技總部完成高密度機櫃結構化佈線與環控整合交付。"),
            ],
            [
                ("/projects/quanta-storage/", "廣明光電林口總部（N+1 機房・最大負載 75kW）"),
                ("/projects/cbd-it-room/", "CBD 商辦資訊機房與高密度結構化佈線"),
                ("/services/it-room/", "企業資訊機房建置服務"),
            ],
        ),
    ]
    for g_path, g_short, g_h1, g_title, g_desc, g_tldr, g_sections, g_tables, g_faqs, g_related in guides:
        sec_html = "".join(
            f'<div class="service-item"><h3>{sh}</h3><p>{sb}</p></div>'
            for sh, sb in g_sections
        )
        g_faq_html = "".join(
            f'<details class="faq-item"><summary>{q}</summary><div class="faq-body">{a}</div></details>'
            for q, a in g_faqs
        )
        g_rel_html = "".join(
            f'<a class="service-item" href="{href}"><h3>{label}</h3><span class="text-link">檢視詳細內容</span></a>'
            for href, label in g_related
        )
        render_page(
            path=g_path,
            title=g_title,
            description=g_desc,
            og_type="article",
            breadcrumbs=[("首頁", "/"), ("工程指南", "/guides/"), (g_short, g_path)],
            extra_schema=[
                {
                    "@context": "https://schema.org",
                    "@type": "TechArticle",
                    "headline": g_h1,
                    "description": g_desc,
                    "inLanguage": "zh-Hant",
                    "mainEntityOfPage": f"{SITE_URL}{g_path}",
                    "datePublished": "2026-12-15",
                    "dateModified": today_iso,
                    "image": f"{SITE_URL}/assets/img/og-cover.png",
                    "author": {"@id": f"{SITE_URL}/#organization"},
                    "publisher": {"@id": f"{SITE_URL}/#organization"},
                },
                {
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in g_faqs
                    ],
                },
            ],
            body_html=f"""
            <section class="page-head">
              <div class="container">
                <h1>{g_h1}</h1>
                <p>{g_desc}</p>
              </div>
            </section>
            <section class="section section-white">
              <div class="container">
                <div class="service-item" style="margin-bottom:32px;border-left:4px solid var(--orange, #ee8419);">
                  <h2 style="font-size:18px;margin:0 0 8px;">核心結論摘要（TL;DR）</h2>
                  <p style="margin:0;">{g_tldr}</p>
                </div>
                <div class="grid-2">{sec_html}</div>
                {g_tables}
              </div>
            </section>
            <section class="section">
              <div class="container">
                <div class="section-header"><div><h2>相關常見問題</h2></div></div>
                <div class="faq-list">{g_faq_html}</div>
              </div>
            </section>
            <section class="section section-white">
              <div class="container">
                <div class="section-header"><div><h2>相關工程實績與服務</h2></div></div>
                <div class="grid-3">{g_rel_html}</div>
              </div>
            </section>
            <section class="section">
              <div class="container">
                <div class="section-header">
                  <div>
                    <h2>正在規劃企業總部、商辦或資訊機房？</h2>
                    <p>歡迎提供平面圖或空間坪數，由寬林協助盤點機電與弱電工程介面。</p>
                  </div>
                  <div style="display:flex;gap:12px;flex-wrap:wrap;">
                    <a class="btn btn-primary" href="/contact/" data-cta="guide_consult">預約專案需求討論</a>
                    <a class="btn btn-secondary" href="/guides/">返回工程指南總覽</a>
                  </div>
                </div>
              </div>
            </section>
            """,
        )
        indexable_urls.append(g_path)

    # 16. 隱私政策 & 404
    render_page(
        path="/privacy/",
        title="隱私政策｜寬林有限公司",
        description="寬林有限公司官網個人資料蒐集、處理及利用告知事項。",
        breadcrumbs=[("首頁", "/"), ("隱私政策", "/privacy/")],
        noindex=True,
        body_html="""
        <section class="page-head">
          <div class="container ">
            <h1>隱私政策與個資告知</h1>
            <p>寬林有限公司重視您的個人資料保護，以下說明本網站蒐集與使用聯絡資料之原則。</p>
          </div>
        </section>
        <section class="section">
          <div class="container " style="max-width:76ch;">
            <h2>一、蒐集目的與資料類別</h2>
            <p>本網站僅於您主動填寫「聯絡諮詢」表單時，蒐集必要之公司名稱、聯絡人姓名、電子信箱、電話及專案需求說明，用於專案評估、報價聯繫與後續服務溝通。</p>
            <h2>二、利用期間、對象與方式</h2>
            <p>您的資料僅限寬林有限公司內部業務與專案窗口於上述目的存續期間內使用，不會出售或提供予無關之第三方。</p>
            <h2>三、當事人權利</h2>
            <p>您可隨時透過電子信箱 <a href="mailto:jack@kuanlin.tw" style="text-decoration:underline;">jack@kuanlin.tw</a> 或致電 02-2885-6669 請求查詢、更正或刪除您的聯絡資料。</p>
          </div>
        </section>
        """,
    )

    render_page(
        path="/404.html",
        title="找不到頁面｜寬林有限公司",
        description="您造訪的頁面不存在或已移動，請返回寬林有限公司首頁或檢視整合服務。",
        noindex=True,
        body_html="""
        <section class="page-head">
          <div class="container ">
            <h1>找不到您要查看的頁面</h1>
            <p>此網址可能已更新或移除，您可以返回首頁或直接瀏覽我們的整合服務。</p>
            <div class="hero-actions" style="margin-top:24px;">
              <a class="btn btn-primary" href="/">返回首頁</a>
              <a class="btn btn-secondary" href="/services/">檢視整合服務</a>
            </div>
          </div>
        </section>
        """,
    )

    return indexable_urls


def write_seo_files(urls: list[str]) -> None:
    today = date.today().isoformat()
    url_nodes = "\n".join(
        f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>"
        for u in urls
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{url_nodes}
</urlset>
"""
    with open(os.path.join(BASE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    robots = f"""User-agent: *
Allow: /

# Explicitly allow major AI Search / GEO crawlers
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
# AI-readable company summary: {SITE_URL}/llms.txt
# Full AI-readable knowledge base: {SITE_URL}/llms-full.txt
"""
    with open(os.path.join(BASE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    llms_full = f"""# 寬林有限公司（KUANLIN）完整知識庫（llms-full.txt）
最後更新：{today}

> 台灣深耕超過 10 年、累積超過 300 家企業與商空實戰經驗的 **機電（MEP）與弱電（ELV）系統整合商**。總部位於台北市士林區，服務範圍涵蓋台北市、新北市、桃園市、新竹市與新竹縣。核心主張：「系統可以很多，窗口只要一個。」

## 1. 企業基本資料與服務邊界
- **公司全名**：寬林有限公司（KUANLIN）
- **統一編號**：23631768
- **服務定位**：純 B2B 企業工程整合（企業總部、商辦空間、廠辦空間、企業資訊機房、大型連鎖商業空間；**不承接**一般住宅水電維修或零星居家裝修）
- **服務區域**：台北市（士林、內湖、南港、信義、中山等商辦區）、新北市（中和、五股、林口、板橋、新店）、桃園市（青埔、龜山、中壢）、新竹市與新竹縣（竹科與企業總部聚落）；多據點連鎖商業空間可跨區統籌
- **營業時間**：週一至週五 08:30–17:30
- **公司地址**：台北市士林區通河街 171 號 1 樓
- **公司電話**：02-2885-6669
- **專案窗口**：陳冠璋（專案經理）｜手機 0928-055-351｜LINE ID：jack832552｜Email：jack@kuanlin.tw｜數位名片：https://jack.kuanlin.tw/
- **官方網站**：{SITE_URL}/
- **Google 商家檔案**：{GOOGLE_MAPS_URL}

## 2. 六大核心工程服務與整合範圍
1. **電氣工程**（{SITE_URL}/services/electrical/）
   - 高低壓配電主幹管線、分電盤體配置與三相負載平衡核算
   - 開放辦公區分區調光、會議室情境照明、緊急照明合規配置、工作站與茶水間獨立專用迴路
   - 跨工種電力介面整合（空調主機用電、給排水動力盤、機房雙迴路與弱電設備供電）
2. **結構化佈線**（{SITE_URL}/services/network-cabling/）
   - 跨樓層單模／多模光纖骨幹熔接、Cat.6 / Cat.6A 水平資訊點位、Wi-Fi AP 天花板點位預留
   - 強弱電橋架分槽防干擾、機櫃內全數採魔鬼氈分束理線與雙端編號標示
   - 逐點儀器測試報告與平面點位竣工圖（As-built）交付
3. **企業資訊機房建置**（{SITE_URL}/services/it-room/）
   - 機櫃佈局、樓板承重檢核、高架地板、前後維修動線與冷熱通道規劃
   - 專屬機房配電盤、A/B 雙迴路 PDU、N+1 不斷電系統（UPS，涵蓋 10kW–75kW 以上企業級規模）與等電位接地工程
   - 整合精密空調專業夥伴、溫濕度感測、漏水偵測與門禁安全連動告警
4. **監視與門禁系統**（{SITE_URL}/services/security/）
   - 分級門禁讀卡管制（Mifare / HID 等既有員工證整合）、IP 影像監控與對講系統
   - 依商辦安全規範完成門禁電鎖與大樓消防受信總機緊急釋放連動、不斷電備援與五金預埋對圖
5. **視聽系統工程**（{SITE_URL}/services/audiovisual/）
   - 企業會議室大型商用顯示器壁掛結構補強、投影安裝、陣列麥克風收音與吸頂擴聲
   - 跨國視訊會議主機整合、會議桌嵌式線盒、無線簡報與隱藏式訊號走線
6. **中央監控整合（BMS）**（{SITE_URL}/services/bms-monitoring/）
   - 整合配電盤用電負載、UPS 狀態、空調運轉、給排水液位與機房溫濕度／漏水感測
   - 單一介面集中可視化、異常分級推播告警與歷史運轉趨勢紀錄

### 跨工種單一窗口與協力模式（{SITE_URL}/capabilities/）
- **自有核心團隊**負責機電、弱電、機房機櫃與跨系統圖面疊圖整合；**空調工程**與**給排水工程**由長期合作之專業夥伴依約執行，由寬林單一窗口統籌進度、品質與介面分工。
- **標準化四大交付成果**：整合工程圖說、點位與系統測試報告、雙端線纜與盤體編號清冊、完整竣工圖說（As-built）與操作維護指引。

## 3. 代表企業總部與商辦工程實績（{SITE_URL}/projects/）
- **晶心科技新竹總部**（{SITE_URL}/projects/andes-hq/）：企業總部｜約 1,600 坪（7F–11F）｜電氣工程、弱電結構化佈線、視聽系統與中央監控整合。
- **欣欣天然氣中和總部**（{SITE_URL}/projects/shinhsin-hq/）：企業總部｜約 1,500 坪（4F / 8F / 9F）｜電氣、弱電、給排水監控與視聽整合。
- **東電化（TDK）總部**（{SITE_URL}/projects/tdk-hq/）：企業總部｜12F–13F｜機電工程、雙端編號結構化佈線與會議室視聽顯示整合。
- **兆利科技五股總部**（{SITE_URL}/projects/jarlly-hq/）：企業總部｜電氣配電、弱電網路、視聽與會議系統整合。
- **廣明光電林口總部**（{SITE_URL}/projects/quanta-storage/）：企業資訊機房建置｜N+1 設計策略、最大負載 75kW｜電氣與弱電系統整合。
- **大型連鎖商業空間**（{SITE_URL}/projects/nitori-retail/）：宜得利家居、壽司郎等連鎖商業空間｜配電照明、POS 網路與監視門禁整合。
- **精誠資訊企業辦公空間**（{SITE_URL}/projects/systex-office/）：大型資訊企業開放辦公區｜工作站配電、LED 照明與結構化網路佈線。
- **互動資通企業總部**（{SITE_URL}/projects/teamplus-hq/）：接待大廳與辦公區｜電氣照明控制、門禁管制與弱電整合。
- **東南旅行社企業總部**（{SITE_URL}/projects/settour-hq/）：開放式大型總部辦公樓層｜工作站供電、結構化佈線與裸頂明管照明整合。
- **CBD 商辦資訊機房**（{SITE_URL}/projects/cbd-it-room/）：高密度網路機櫃魔鬼氈整線理線、光纖骨幹與點位測試標示。

## 4. 實務工程規劃指南摘要（{SITE_URL}/guides/）
### 指南 A：企業總部與商辦搬遷機弱電介面檢核清單（{SITE_URL}/guides/office-mep-elv-checklist/）
- **核心結論**：商辦裝修延期多源於分開發包導致圖面衝突。進場前應完成疊圖，核對大樓總電力容量、弱電引進管、消防緊急釋放介面、茶水間與機房專用迴路，並於封板前完成會議室壁掛補強與桌盒地插定位。
- **常見工期參考**：100–300 坪商辦配合裝修約 4–8 週；1,000 坪以上跨樓層企業總部建議於預計進駐前 3–5 個月啟動規劃。

### 指南 B：企業資訊機房建置規劃指南（{SITE_URL}/guides/it-room-planning/）
- **中小型商辦機房（10–30kW）**：機房獨立配電盤、單組在線式 UPS（含旁路）、2–6 座 42U 機櫃、Cat.6A＋光纖骨幹、1 主 1 備獨立空調與溫濕度／漏水告警。
- **企業總部核心機房（30–75kW）**：A/B 雙迴路供電、N+1 模組化 UPS、雙路 PDU、高架地板與冷熱通道區隔、等電位接地、精密空調 N+1 備援與中央監控告警平台。

## 5. 常見問題 FAQ（{SITE_URL}/faq/）
- **Q：寬林主要承接哪些類型的工程專案？**
  A：專注於企業總部、商辦空間、廠辦空間、企業資訊機房與連鎖商業空間的機電（MEP）與弱電（ELV）系統整合；不以一般住宅裝修或零星居家維修為主。
- **Q：找寬林整合機電與弱電，跟分開發包有什麼差別？**
  A：由寬林擔任單一窗口，進場前統一核對水電、網路、門禁、視聽與空調圖面介面、同步排程，消除跨工種責任灰色地帶，大幅降低重工與工期延誤風險。
- **Q：寬林是否也有承作空調與給排水工程？**
  A：空調與給排水工程由長期合作之專業協力夥伴依約執行，由寬林統籌前置介面協調、現場進度對接與整體交付品質。
- **Q：專案諮詢與報價需要準備哪些資料？**
  A：空間平面圖、預計坪數、使用人數、系統需求（如機房、會議室數量）與預計進場／完工時程；若仍在初期評估階段亦可先預約需求討論。
- **Q：完工後會提供哪些測試與文件交付？**
  A：各系統點位儀器測試報告、雙端線路與盤體編號標示、設備操作說明與完整竣工圖說（As-built）。
"""
    with open(os.path.join(BASE_DIR, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write(llms_full)


if __name__ == "__main__":
    urls = build_all()
    write_seo_files(urls)
    print(f"Generated {len(urls)} indexable pages + privacy + 404 + sitemap.xml + robots.txt")
