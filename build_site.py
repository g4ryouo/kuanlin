#!/usr/bin/env python3
"""
寬林有限公司 KUANLIN — 靜態官網建置腳本（由 content.json 驅動）
讀取 content.json 產出全站靜態頁、sitemap.xml、robots.txt、llms.txt 與 llms-full.txt。
"""
import html as html_lib
import json
import os
from datetime import date

SITE_URL = "https://www.kuanlin.tw"
GA4_ID = "G-E3BNPYLHHM"
GSC_META_CONTENT = "0oKAYG2KfuXfZpWACbSlV7zhi1GyA_1KkTsbhjm7ng8"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

NAV_ITEMS = [
    ("/", "首頁"),
    ("/services/", "整合服務"),
    ("/capabilities/", "整合能力"),
    ("/solutions/", "適用場域"),
    ("/projects/", "工程實績"),
    ("/about/", "關於寬林"),
    ("/faq/", "常見問題"),
]


def esc(s: str) -> str:
    return html_lib.escape(str(s or ""), quote=True)


def load_content() -> dict:
    with open(os.path.join(BASE_DIR, "content.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def build_org_schema(data: dict) -> dict:
    c = data["company"]
    services = data.get("services", [])
    return {
        "@context": "https://schema.org",
        "@type": ["Organization", "LocalBusiness"],
        "@id": f"{SITE_URL}/#organization",
        "name": c["name"],
        "alternateName": c["alternateName"],
        "url": SITE_URL,
        "logo": f"{SITE_URL}/assets/img/kuanlin-logo.png",
        "image": f"{SITE_URL}/assets/img/og-cover.png",
        "telephone": "+886-2-2885-6669",
        "email": c["email"],
        "taxID": c["taxID"],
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
            "name": f"{c['contactPerson']}（{c['contactTitle']}）",
            "telephone": "+886-2-2885-6669",
            "email": c["email"],
            "areaServed": "TW",
            "availableLanguage": ["zh-Hant"],
        },
        "hasMap": c["googleMapsUrl"],
        "sameAs": [
            c["digitalCardUrl"],
            c["googleMapsUrl"],
        ],
        "areaServed": [
            {"@type": "AdministrativeArea", "name": "台灣本島"},
            {"@type": "City", "name": "台北市"},
            {"@type": "City", "name": "新北市"},
            {"@type": "City", "name": "桃園市"},
            {"@type": "City", "name": "新竹市"},
            {"@type": "AdministrativeArea", "name": "新竹縣"},
            {"@type": "City", "name": "台中市"},
            {"@type": "City", "name": "台南市"},
            {"@type": "City", "name": "高雄市"},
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
            "name": "企業機電（MEP）與弱電（ELV）核心工程服務",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": s["name"],
                        "url": f"{SITE_URL}/services/{s['slug']}/",
                    },
                }
                for s in services
            ],
        },
    }


def ga4_snippet() -> str:
    if not GA4_ID:
        return "<!-- GA4 追蹤碼：於 build_site.py 填入 GA4_ID 後自動啟用 -->"
    return f"""<script>
  (function () {{
    var h = location.hostname;
    if (h === 'localhost' || h === '127.0.0.1' || /\\.pages\\.dev$/i.test(h)) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {{ dataLayer.push(arguments); }};
    gtag('js', new Date());
    gtag('config', '{GA4_ID}', {{ anonymize_ip: true }});
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id={GA4_ID}';
    document.head.appendChild(s);
  }})();
</script>"""


def render_page(
    data: dict,
    org_schema: dict,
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
    c = data["company"]
    canonical = f"{SITE_URL}{path}"
    schemas = [org_schema]
    if path == "/":
        schemas.append({
            "@context": "https://schema.org",
            "@type": "WebSite",
            "@id": f"{SITE_URL}/#website",
            "name": c["name"],
            "alternateName": c["alternateName"],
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
            f'<li><a href="{href}">{esc(name)}</a></li>' if i < len(breadcrumbs) - 1 else f'<li aria-current="page">{esc(name)}</li>'
            for i, (name, href) in enumerate(breadcrumbs)
        )
        bc_html = f'<nav class="breadcrumb" aria-label="麵包屑導覽"><div class="container"><ol>{items}</ol></div></nav>'

    robots_meta = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    og_img_url = f"{SITE_URL}{og_image}" if og_image else f"{SITE_URL}/assets/img/og-cover.png"
    preload_tag = f'<link rel="preload" as="image" href="{esc(preload_hero)}" fetchpriority="high">' if preload_hero else ""

    direct_bar_html = ""
    if path not in ("/contact/", "/404.html"):
        direct_bar_html = f"""
  <section class="direct-bar" aria-label="快速聯繫寬林與{esc(c['contactPerson'])}">
    <div class="container direct-bar-inner">
      <div>
        <h2>{esc(c['directBarHeading'])}</h2>
        <p>由{esc(c['contactTitle'])} <strong>{esc(c['contactPerson'])}</strong> 單一窗口對接｜公司電話 <a href="tel:{esc(c['phoneHref'])}" class="num" style="text-decoration:underline;" data-contact-method="phone">{esc(c['phone'])}</a>｜手機 <a href="tel:{esc(c['mobileHref'])}" class="num" style="text-decoration:underline;" data-contact-method="mobile">{esc(c['mobile'])}</a></p>
      </div>
      <div class="direct-bar-actions">
        <a class="btn btn-primary" href="{esc(c['digitalCardUrl'])}" target="_blank" rel="noopener" data-contact-method="digital_card">聯繫{esc(c['contactPerson'])}（數位名片）</a>
        <a class="btn btn-secondary" href="/contact/" data-cta="direct_bar_form">填寫專案諮詢單</a>
        <a class="btn btn-secondary" href="/" data-cta="direct_bar_home">回寬林首頁</a>
      </div>
    </div>
  </section>"""

    footer_services = "\n".join(
        f'            <li><a href="/services/{esc(s["slug"])}/">{esc(s["name"])}</a></li>'
        for s in data.get("services", [])
    )
    footer_guides = "\n".join(
        f'            <li><a href="/guides/{esc(g["slug"])}/">{esc(g["short"])}</a></li>'
        for g in data.get("guides", [])
    )

    page_html = f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#fafafa">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  {robots_meta}
  <meta name="google-site-verification" content="{GSC_META_CONTENT}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" type="text/plain" href="{SITE_URL}/llms.txt" title="寬林有限公司 AI 摘要">
  <link rel="alternate" type="text/plain" href="{SITE_URL}/llms-full.txt" title="寬林有限公司 完整 AI 知識庫">
  <link rel="icon" href="/favicon.ico?v=2" sizes="any">
  <link rel="icon" type="image/png" href="/favicon-48.png?v=2" sizes="48x48">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2" sizes="180x180">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="zh_TW">
  <meta property="og:site_name" content="{esc(c['name'])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_img_url}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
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
      <a class="brand" href="/" aria-label="{esc(c['name'])}首頁">
        <img src="/assets/img/kuanlin-logo.png" alt="{esc(c['name'])}" width="115" height="48">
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
          <img src="/assets/img/kuanlin-logo.png" alt="{esc(c['name'])}" width="101" height="42" style="height:42px;width:auto;margin-bottom:14px;">
          <p style="margin:0;font-size:14px;color:var(--muted);max-width:34ch;">
            {esc(c['footerDesc'])}
          </p>
        </div>
        <div>
          <p class="footer-title">六大核心服務</p>
          <ul class="footer-links">
{footer_services}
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
{footer_guides}
            <li><a href="/privacy/">隱私政策</a></li>
          </ul>
        </div>
        <div>
          <p class="footer-title">聯絡資訊</p>
          <ul class="footer-links">
            <li>窗口：<a href="{esc(c['digitalCardUrl'])}" target="_blank" rel="noopener" data-contact-method="digital_card" style="color:var(--blue);font-weight:600;">{esc(c['contactPerson'])} 數位名片</a></li>
            <li>電話：<a href="tel:{esc(c['phoneHref'])}" class="num" data-contact-method="phone">{esc(c['phone'])}</a></li>
            <li>信箱：<a href="mailto:{esc(c['email'])}" data-contact-method="email">{esc(c['email'])}</a></li>
            <li>地址：<a href="{esc(c['googleMapsUrl'])}" target="_blank" rel="noopener" data-contact-method="google_maps">{esc(c['address'])}</a></li>
            <li>統編：<span class="num">{esc(c['taxID'])}</span></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© {date.today().year} {esc(c['name'])} 版權所有</span>
        <span>MEP &amp; ELV Systems Integration</span>
      </div>
    </div>
  </footer>
  <div class="brand-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div>

  <nav class="mobile-dock" aria-label="手機快速聯繫">
    <a href="tel:{esc(c['phoneHref'])}" data-contact-method="mobile_dock_phone">撥打電話</a>
    <a href="{esc(c['digitalCardUrl'])}" target="_blank" rel="noopener" data-contact-method="mobile_dock_card">冠璋名片</a>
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
        f.write(page_html)


EDITORIAL_DIAGRAM_SVG = """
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
                <path class="diagram-flow-line" d="M 308 87 C 358 87, 358 156, 408 156" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 155 C 354 155, 360 172, 408 172" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 223 C 354 223, 360 192, 408 192" fill="none" stroke="#2eab5a" stroke-width="1.6"/>
                <path class="diagram-flow-line" d="M 308 291 C 358 291, 358 210, 408 210" fill="none" stroke="#a9582a" stroke-width="1.6"/>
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
                <path class="diagram-flow-line-rev" d="M 712 156 C 762 156, 762 87, 812 87" fill="none" stroke="#ee8419" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 172 C 760 172, 766 155, 812 155" fill="none" stroke="#ee8419" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 192 C 760 192, 766 223, 812 223" fill="none" stroke="#0288d1" stroke-width="1.6"/>
                <path class="diagram-flow-line-rev" d="M 712 210 C 762 210, 762 291, 812 291" fill="none" stroke="#2eab5a" stroke-width="1.6"/>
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

CLIENT_LOGOS_ITEMS = """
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


def build_all(data: dict) -> list[str]:
    org_schema = build_org_schema(data)
    today_iso = date.today().isoformat()
    indexable_urls: list[str] = []
    c = data["company"]
    h = data["home"]
    services = data["services"]
    projects = data["projects"]
    guides = data["guides"]

    # Build reusable Service cards carousel
    service_tabs = "\n".join(
        f'                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="{"true" if idx == 0 else "false"}">{esc(s["name"][:4] if len(s["name"]) > 5 else s["name"])}</button>'
        for idx, s in enumerate(services)
    )
    service_card_items = "\n".join(
        f"""              <a class="service-item" href="/services/{esc(s['slug'])}/">
                <img class="service-thumb" src="{esc(s['photo'])}" alt="{esc(s.get('photoAlt', s['name']))}" width="640" height="400" loading="lazy">
                <h3>{esc(s['name'])}</h3>
                <p>{esc(s['cardDesc'])}</p>
                <div class="service-tags">{"".join(f'<span class="service-tag">{esc(t)}</span>' for t in s.get('tags', []))}</div>
                <span class="text-link">{esc(s.get('linkText', '了解詳情'))}</span>
              </a>"""
        for s in services
    )
    service_cards_html = f"""
            <div data-carousel-wrap>
              <div class="mobile-pill-tabs" role="tablist" aria-label="快速切換核心服務">
{service_tabs}
              </div>
              <div class="grid-3 mobile-carousel">
{service_card_items}
              </div>
              <div class="mobile-swipe-hint">
                <span>點上方標籤或左右滑動切換服務</span>
                <span class="num" data-carousel-counter>1 / {len(services)}</span>
              </div>
            </div>"""

    single_window_band = f"""
        <section class="section section-dark">
          <div class="container">
            <div class="section-header" data-reveal>
              <div>
                <h2>{esc(h['singleWindowHeading'])}</h2>
                <p>{esc(h['singleWindowSub'])}</p>
              </div>
              <a class="btn btn-secondary" href="/capabilities/" data-cta="band_capabilities">了解整合能力</a>
            </div>
            {EDITORIAL_DIAGRAM_SVG}
          </div>
        </section>"""

    # 01. 首頁
    kpis_html = "\n".join(
        f"""                <div class="kpi-item">
                  <strong class="num" data-count-to="{int(k['value'])}" data-count-suffix="{esc(k['suffix'])}">{esc(k['display'])}</strong>
                  <span>{esc(k['label'])}</span>
                </div>"""
        for k in h["kpis"]
    )
    proj_by_slug = {p["slug"]: p for p in projects}
    featured_projects = [proj_by_slug[s] for s in h.get("featuredProjectSlugs", []) if s in proj_by_slug]
    if not featured_projects:
        featured_projects = projects[:4]
    feat_tabs = "\n".join(
        f'                <button class="mobile-pill-tab" type="button" role="tab" aria-selected="{"true" if idx == 0 else "false"}">{esc(p["name"][:6])}</button>'
        for idx, p in enumerate(featured_projects)
    )
    feat_cards = "\n".join(
        f"""              <a class="project-card" href="/projects/{esc(p['slug'])}/">
                <img class="project-photo" src="{esc(p['heroPhoto'])}" alt="{esc(p['name'])} 實景" width="1280" height="800" loading="lazy">
                <h3>{esc(p['name'])}</h3>
                <table class="meta-table">
                  <tr><th>場域規模</th><td class="num">{esc(p['space'])}｜{esc(p['listScale'])}</td></tr>
                  <tr><th>整合範圍</th><td>{esc(p['listScope'])}</td></tr>
                </table>
                <span class="text-link">檢視案例說明</span>
              </a>"""
        for p in featured_projects
    )
    process_html = "\n".join(
        f"""              <div class="service-item">
                <span class="step-num">{esc(st['step'])}</span>
                <h3>{esc(st['title'])}</h3>
                <p>{esc(st['desc'])}</p>
              </div>"""
        for st in h["processSteps"]
    )

    render_page(
        data, org_schema,
        path="/",
        title=h["title"],
        description=h["description"],
        preload_hero=h["heroPhoto"],
        body_html=f"""
        <section class="hero">
          <div class="container hero-grid">
            <div class="hero-copy">
              <div class="hero-brand-mark"><span class="mini-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span>{esc(h['heroEyebrow'])}</div>
              <h1>{esc(h['heroH1Line1'])}<br>{esc(h['heroH1Line2'])}</h1>
              <p class="hero-lead">{esc(h['heroLead'])}</p>
              <div class="hero-actions">
                <a class="btn btn-primary" href="/contact/" data-cta="hero_consult">討論商空專案</a>
                <a class="btn btn-secondary" href="/projects/" data-cta="hero_projects">檢視工程實績</a>
              </div>
              <div class="kpi-strip">
{kpis_html}
              </div>
            </div>
            <div class="hero-media">
              <img class="hero-photo" src="{esc(h['heroPhoto'])}" alt="{esc(h['heroPhotoAlt'])}" width="1280" height="960" data-parallax>
              <div class="hero-glass-badge">
                <span><i class="hero-glass-dot" aria-hidden="true"></i><strong>{esc(h['heroBadgeTitle'])}</strong>{esc(h['heroBadgeScale'])}</span>
                <span>{esc(h['heroBadgeScope'])}</span>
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
                {CLIENT_LOGOS_ITEMS}
                <div style="display:contents;" aria-hidden="true">{CLIENT_LOGOS_ITEMS}</div>
              </div>
            </div>
          </div>
        </section>

        <section class="section section-white" data-reveal>
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>{esc(h['servicesHeading'])}</h2>
                <p>{esc(h['servicesSub'])}</p>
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
                <h2>{esc(h['projectsHeading'])}</h2>
                <p>{esc(h['projectsSub'])}</p>
              </div>
              <a class="btn btn-secondary" href="/projects/" data-cta="home_all_projects">檢視工程實績</a>
            </div>
            <div data-carousel-wrap>
              <div class="mobile-pill-tabs" role="tablist" aria-label="快速切換代表案例">
{feat_tabs}
              </div>
              <div class="grid-2 mobile-carousel">
{feat_cards}
              </div>
              <div class="mobile-swipe-hint">
                <span>點上方標籤或左右滑動切換實績</span>
                <span class="num" data-carousel-counter>1 / {len(featured_projects)}</span>
              </div>
            </div>
          </div>
        </section>

        <section class="section section-white">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>{esc(h['processHeading'])}</h2>
                <p>{esc(h['processSub'])}</p>
              </div>
            </div>
            <div class="grid-4">
{process_html}
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/")

    # 02. 關於寬林
    ab = data["about"]
    render_page(
        data, org_schema,
        path="/about/",
        title=ab["title"],
        description=ab["description"],
        breadcrumbs=[("首頁", "/"), ("關於寬林", "/about/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(ab['h1'])}</h1>
            <p>{esc(ab['lead'])}</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header"><div><h2>{esc(ab['milestonesHeading'])}</h2></div></div>
            <div class="grid-3">
              {"".join(f'<div class="service-item"><span class="step-num">{esc(m["step"])}</span><h3>{esc(m["title"])}</h3><p>{esc(m["desc"])}</p></div>' for m in ab['milestones'])}
            </div>
          </div>
        </section>
        {single_window_band}
        <section class="section">
          <div class="container ">
            <div class="section-header"><div><h2>{esc(ab['valuesHeading'])}</h2></div></div>
            <div class="grid-4">
              {"".join(f'<div class="service-item"><h3>{esc(v["title"])}</h3><p>{esc(v["desc"])}</p></div>' for v in ab['values'])}
            </div>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header">
              <div>
                <h2>{esc(ab['regionsHeading'])}</h2>
                <p>{esc(ab['regionsSub'])}</p>
              </div>
            </div>
            <div class="grid-2">
              {"".join(f'<div class="service-item"><h3>{esc(rc["title"])}</h3><p>{esc(rc["desc"])}</p></div>' for rc in ab['regionsCards'])}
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
              <tr><th>公司名稱</th><td>{esc(c['name'])}（{esc(c['alternateName'])}）</td></tr>
              <tr><th>統一編號</th><td class="num">{esc(c['taxID'])}</td></tr>
              <tr><th>實戰資歷</th><td>深耕逾 10 年｜累積超過 300 家企業與商空實戰經驗</td></tr>
              <tr><th>服務區域</th><td>{esc(c['areaServedText'])}</td></tr>
              <tr><th>營業時間</th><td class="num">{esc(c['hours'])}</td></tr>
              <tr><th>公司地址</th><td><a href="{esc(c['googleMapsUrl'])}" target="_blank" rel="noopener" style="text-decoration:underline;">{esc(c['address'])}（Google 地圖）</a></td></tr>
              <tr><th>專案窗口</th><td>{esc(c['contactPerson'])}（{esc(c['contactTitle'])}）｜<a href="{esc(c['digitalCardUrl'])}" target="_blank" rel="noopener" style="color:var(--blue);font-weight:600;">開啟數位名片</a></td></tr>
              <tr><th>聯絡電話</th><td class="num"><a href="tel:{esc(c['phoneHref'])}">{esc(c['phone'])}</a></td></tr>
              <tr><th>電子信箱</th><td><a href="mailto:{esc(c['email'])}">{esc(c['email'])}</a></td></tr>
            </table>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/about/")

    # 03. 整合服務總覽
    sp = data["servicesPage"]
    render_page(
        data, org_schema,
        path="/services/",
        title=sp["title"],
        description=sp["description"],
        breadcrumbs=[("首頁", "/"), ("整合服務", "/services/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(sp['h1'])}</h1>
            <p>{esc(sp['lead'])}</p>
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

    # 04–09. 核心服務子頁
    for s in services:
        s_path = f"/services/{s['slug']}/"
        cells = "".join(f'<div class="service-item"><h3>{esc(it["title"])}</h3><p>{esc(it["desc"])}</p></div>' for it in s.get("items", []))
        rel_links_html = "".join(
            f'<a class="service-item" href="{esc(r["href"])}"><h3>{esc(r["label"])}</h3><span class="text-link">檢視詳細內容</span></a>'
            for r in s.get("related", [])
        )
        s_faq_html = "".join(
            f'<details class="faq-item"><summary>{esc(f["q"])}</summary><div class="faq-body">{esc(f["a"])}</div></details>'
            for f in s.get("faqs", [])
        )
        extra_schemas = [{
            "@context": "https://schema.org",
            "@type": "Service",
            "@id": f"{SITE_URL}{s_path}#service",
            "name": f"{c['name']}｜{s['name']}",
            "serviceType": s["name"],
            "description": s["description"],
            "url": f"{SITE_URL}{s_path}",
            "provider": {"@id": f"{SITE_URL}/#organization"},
            "areaServed": [
                {"@type": "AdministrativeArea", "name": "台灣本島"},
                {"@type": "City", "name": "台北市"},
                {"@type": "City", "name": "新北市"},
                {"@type": "City", "name": "桃園市"},
                {"@type": "City", "name": "新竹市"},
                {"@type": "AdministrativeArea", "name": "新竹縣"},
                {"@type": "City", "name": "台中市"},
                {"@type": "City", "name": "台南市"},
                {"@type": "City", "name": "高雄市"},
            ],
        }]
        if s.get("faqs"):
            extra_schemas.append({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                    for f in s["faqs"]
                ],
            })
        render_page(
            data, org_schema,
            path=s_path,
            title=s["title"],
            description=s["description"],
            breadcrumbs=[("首頁", "/"), ("整合服務", "/services/"), (s["name"], s_path)],
            extra_schema=extra_schemas,
            og_image=s.get("photo"),
            preload_hero=s.get("photo"),
            body_html=f"""
            <section class="page-head">
              <div class="container service-hero-grid">
                <div class="service-hero-copy">
                  <h1>{esc(s['h1'])}</h1>
                  <p>{esc(s['lead'])}</p>
                  <div class="hero-actions">
                    <a class="btn btn-primary" href="/contact/" data-cta="service_hero_{esc(s['name'])}">討論{esc(s['name'])}需求</a>
                  </div>
                </div>
                <div class="service-hero-media">
                  <img src="{esc(s['photo'])}" alt="{esc(s['name'])}實際工程案例實景" width="1280" height="800">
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
                    <p>參考寬林於台灣本島企業總部與商辦之實際交付案例。</p>
                  </div>
                </div>
                <div class="grid-3">{rel_links_html}</div>
              </div>
            </section>
            <section class="section section-white">
              <div class="container ">
                <div class="section-header"><div><h2>{esc(s['name'])}常見問題</h2></div></div>
                <div class="faq-list">{s_faq_html}</div>
              </div>
            </section>
            <section class="section">
              <div class="container ">
                <div class="section-header">
                  <div>
                    <h2>討論您的{esc(s['name'])}需求</h2>
                    <p>提供場域類型與預計時程，由寬林窗口協助盤點系統介面與報價範圍。</p>
                  </div>
                  <a class="btn btn-primary" href="/contact/" data-cta="service_{esc(s['name'])}">提出工程需求</a>
                </div>
              </div>
            </section>
            """,
        )
        indexable_urls.append(s_path)

    # 10. MEP+ELV 整合能力
    cap = data["capabilities"]
    render_page(
        data, org_schema,
        path="/capabilities/",
        title=cap["title"],
        description=cap["description"],
        breadcrumbs=[("首頁", "/"), ("整合能力", "/capabilities/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(cap['h1'])}</h1>
            <p>{esc(cap['lead'])}</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="section-header"><div><h2>{esc(cap['diagramHeading'])}</h2><p>{esc(cap['diagramSub'])}</p></div></div>
            <div style="margin-bottom:36px;">
              {EDITORIAL_DIAGRAM_SVG}
            </div>
            <div class="grid-2">
              {"".join(f'<div class="service-item"><h3>{esc(cc["title"])}</h3><p>{esc(cc["desc"])}</p></div>' for cc in cap['coreCards'])}
            </div>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <div class="section-header">
              <div>
                <h2>{esc(cap['deliverablesHeading'])}</h2>
                <p>{esc(cap['deliverablesSub'])}</p>
              </div>
            </div>
            <div class="grid-4">
              {"".join(f'<div class="service-item"><h3>{esc(d["title"])}</h3><p>{esc(d["desc"])}</p></div>' for d in cap['deliverables'])}
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/capabilities/")

    # 11. 適用場域
    sol = data["solutions"]
    render_page(
        data, org_schema,
        path="/solutions/",
        title=sol["title"],
        description=sol["description"],
        breadcrumbs=[("首頁", "/"), ("適用場域", "/solutions/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(sol['h1'])}</h1>
            <p>{esc(sol['lead'])}</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container ">
            <div class="grid-2">
              {"".join(f'<div class="service-item"><h3>{esc(card["title"])}</h3><p>{esc(card["desc"])}</p><a class="text-link" href="{esc(card["linkHref"])}">{esc(card["linkText"])}</a></div>' for card in sol['cards'])}
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/solutions/")

    # 12. 工程實績總覽
    pp = data["projectsPage"]
    project_cards = ""
    for p in projects:
        project_cards += f"""
        <a class="project-card" href="/projects/{esc(p['slug'])}/" data-category="{esc(p['cats'])}">
          <img class="project-photo" src="{esc(p['heroPhoto'])}" alt="{esc(p['name'])} 工程實景" width="1280" height="800" loading="lazy">
          <h3>{esc(p['name'])}</h3>
          <table class="meta-table">
            <tr><th>場域類型</th><td>{esc(p['space'])}</td></tr>
            <tr><th>規模條件</th><td class="num">{esc(p['listScale'])}</td></tr>
            <tr><th>服務範圍</th><td>{esc(p['listScope'])}</td></tr>
          </table>
        <span class="text-link">檢視案例詳情</span></a>
        """
    render_page(
        data, org_schema,
        path="/projects/",
        title=pp["title"],
        description=pp["description"],
        breadcrumbs=[("首頁", "/"), ("工程實績", "/projects/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(pp['h1'])}</h1>
            <p>{esc(pp['lead'])}</p>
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

    # 13. 工程實績內頁
    for p in projects:
        c_path = f"/projects/{p['slug']}/"
        gals = p.get("gallery", [])
        gallery_html = ""
        if gals:
            figs = "".join(
                f'<figure class="gallery-figure" data-zoom-src="{esc(g["src"])}" data-zoom-caption="{esc(g["caption"])}">'
                f'<img src="{esc(g["src"])}" alt="{esc(g["caption"])}" width="960" height="600" loading="lazy">'
                f'<figcaption>{esc(g["caption"])}（點擊放大）</figcaption></figure>'
                for g in gals
            )
            gallery_html = f"""
                <div style="margin-top:44px;" data-reveal>
                  <h2 style="font-size:20px;margin:0 0 6px;">現場工藝與完工實景圖組</h2>
                  <p style="margin:0;font-size:14px;color:var(--muted);">點擊任一照片可放大檢視現場施工與交付細節。</p>
                  <div class="gallery-grid">{figs}</div>
                </div>"""
        render_page(
            data, org_schema,
            path=c_path,
            title=p["title"],
            description=p["description"],
            og_image=p["heroPhoto"],
            og_type="article",
            breadcrumbs=[("首頁", "/"), ("工程實績", "/projects/"), (p["name"], c_path)],
            extra_schema=[{
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": p["title"],
                "description": p["description"],
                "inLanguage": "zh-Hant",
                "mainEntityOfPage": f"{SITE_URL}{c_path}",
                "datePublished": "2026-12-15",
                "dateModified": today_iso,
                "image": f"{SITE_URL}{p['heroPhoto']}",
                "author": {"@id": f"{SITE_URL}/#organization"},
                "publisher": {"@id": f"{SITE_URL}/#organization"},
            }],
            body_html=f"""
            <section class="page-head">
              <div class="container ">
                <h1>{esc(p['name'])}</h1>
                <p>{esc(p['description'])}</p>
              </div>
            </section>
            <section class="section section-white">
              <div class="container ">
                <div style="margin-bottom:28px;">
                  <img class="project-photo-hero" src="{esc(p['heroPhoto'])}" alt="{esc(p['name'])} 完工實景" width="1280" height="720">
                </div>
                <div class="spec-bar" style="margin-bottom:36px;">
                  <div class="spec-bar-item"><span>專案名稱</span><strong>{esc(p['name'])}</strong></div>
                  <div class="spec-bar-item"><span>空間規模</span><strong class="num">{esc(p['scale'])}</strong></div>
                  <div class="spec-bar-item"><span>整合窗口</span><strong>寬林單一窗口統籌</strong></div>
                  <div class="spec-bar-item"><span>交付標準</span><strong>測試報告 ＋ As-built 竣工圖</strong></div>
                </div>
                <div class="grid-2" style="margin-bottom:44px;">
                  <div class="service-item">
                    <h3>專案背景與介面挑戰</h3>
                    <p>{esc(p['bg'])}</p>
                    <table class="meta-table" style="margin-top:12px;">
                      <tr><th>整合範圍</th><td>{esc(p['scope'])}</td></tr>
                    </table>
                  </div>
                  <div class="service-item">
                    <h3>系統整合方式與成果</h3>
                    <p>{esc(p['sol'])}</p>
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
    fp = data["faqPage"]
    faq_html = "".join(
        f'<details class="faq-item"><summary>{esc(f["q"])}</summary><div class="faq-body">{esc(f["a"])}</div></details>'
        for f in fp["faqs"]
    )
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in fp["faqs"]
        ],
    }
    render_page(
        data, org_schema,
        path="/faq/",
        title=fp["title"],
        description=fp["description"],
        breadcrumbs=[("首頁", "/"), ("常見問題", "/faq/")],
        extra_schema=[faq_schema],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(fp['h1'])}</h1>
            <p>{esc(fp['lead'])}</p>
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
    cp = data["contactPage"]
    render_page(
        data, org_schema,
        path="/contact/",
        title=cp["title"],
        description=cp["description"],
        breadcrumbs=[("首頁", "/"), ("聯絡諮詢", "/contact/")],
        body_html=f"""
        <section class="page-head">
          <div class="container ">
            <h1>{esc(cp['h1'])}</h1>
            <p>{esc(cp['lead'])}</p>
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
                <h3>直接聯繫{esc(c['contactTitle'])} {esc(c['contactPerson'])}</h3>
                <p style="color:var(--ink-secondary);margin-top:0;">{esc(cp['cardIntro'])}</p>
                <div style="margin:18px 0 24px;">
                  <a class="btn btn-primary" href="{esc(c['digitalCardUrl'])}" target="_blank" rel="noopener" data-contact-method="digital_card">開啟{esc(c['contactPerson'])}數位名片（jack.kuanlin.tw）</a>
                </div>
                <table class="meta-table">
                  <tr><th>專案窗口</th><td>{esc(c['contactPerson'])}（{esc(c['contactTitle'])}）</td></tr>
                  <tr><th>公司電話</th><td class="num"><a href="tel:{esc(c['phoneHref'])}" data-contact-method="phone">{esc(c['phone'])}</a></td></tr>
                  <tr><th>聯絡手機</th><td class="num"><a href="tel:{esc(c['mobileHref'])}" data-contact-method="mobile">{esc(c['mobile'])}</a></td></tr>
                  <tr><th>傳真號碼</th><td class="num">{esc(c['fax'])}</td></tr>
                  <tr><th>電子信箱</th><td><a href="mailto:{esc(c['email'])}" data-contact-method="email">{esc(c['email'])}</a></td></tr>
                  <tr><th>LINE ID</th><td><a href="{esc(c['lineUrl'])}" target="_blank" rel="noopener" data-contact-method="line">{esc(c['lineId'])}</a></td></tr>
                  <tr><th>公司地址</th><td>{esc(c['address'])}</td></tr>
                </table>
              </div>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/contact/")

    # 16. 工程指南總覽與子頁
    gp = data["guidesPage"]
    guide_hub_cards = "".join(
        f"""              <a class="service-item" href="/guides/{esc(g['slug'])}/">
                <span class="step-num">GUIDE {idx + 1:02d}</span>
                <h3>{esc(g['h1'])}</h3>
                <p>{esc(g['description'])}</p>
                <span class="text-link">閱讀{esc(g['short'])}</span>
              </a>"""
        for idx, g in enumerate(guides)
    )
    render_page(
        data, org_schema,
        path="/guides/",
        title=gp["title"],
        description=gp["description"],
        breadcrumbs=[("首頁", "/"), ("工程指南", "/guides/")],
        extra_schema=[{
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": gp["title"],
            "description": gp["description"],
            "url": f"{SITE_URL}/guides/",
            "inLanguage": "zh-Hant",
            "publisher": {"@id": f"{SITE_URL}/#organization"},
        }],
        body_html=f"""
        <section class="page-head">
          <div class="container">
            <h1>{esc(gp['h1'])}</h1>
            <p>{esc(gp['lead'])}</p>
          </div>
        </section>
        <section class="section section-white">
          <div class="container">
            <div class="grid-2">
{guide_hub_cards}
            </div>
          </div>
        </section>
        <section class="section">
          <div class="container">
            <div class="section-header">
              <div>
                <h2>需要針對您的空間平面圖做前置介面盤點？</h2>
                <p>服務範圍涵蓋{esc(c['areaServedText'])}，歡迎提供空間坪數與預計時程。</p>
              </div>
              <a class="btn btn-primary" href="/contact/" data-cta="guides_hub_consult">預約專案需求討論</a>
            </div>
          </div>
        </section>
        """,
    )
    indexable_urls.append("/guides/")

    for g in guides:
        g_path = f"/guides/{g['slug']}/"
        sec_html = "".join(
            f'<div class="service-item"><h3>{esc(s["title"])}</h3><p>{esc(s["desc"])}</p></div>'
            for s in g.get("sections", [])
        )
        g_faq_html = "".join(
            f'<details class="faq-item"><summary>{esc(f["q"])}</summary><div class="faq-body">{esc(f["a"])}</div></details>'
            for f in g.get("faqs", [])
        )
        g_rel_html = "".join(
            f'<a class="service-item" href="{esc(r["href"])}"><h3>{esc(r["label"])}</h3><span class="text-link">檢視詳細內容</span></a>'
            for r in g.get("related", [])
        )
        g_schemas = [{
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": g["h1"],
            "description": g["description"],
            "inLanguage": "zh-Hant",
            "mainEntityOfPage": f"{SITE_URL}{g_path}",
            "datePublished": "2026-12-15",
            "dateModified": today_iso,
            "image": f"{SITE_URL}/assets/img/og-cover.png",
            "author": {"@id": f"{SITE_URL}/#organization"},
            "publisher": {"@id": f"{SITE_URL}/#organization"},
        }]
        if g.get("faqs"):
            g_schemas.append({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                    for f in g["faqs"]
                ],
            })
        render_page(
            data, org_schema,
            path=g_path,
            title=g["title"],
            description=g["description"],
            og_type="article",
            breadcrumbs=[("首頁", "/"), ("工程指南", "/guides/"), (g["short"], g_path)],
            extra_schema=g_schemas,
            body_html=f"""
            <section class="page-head">
              <div class="container">
                <h1>{esc(g['h1'])}</h1>
                <p>{esc(g['description'])}</p>
              </div>
            </section>
            <section class="section section-white">
              <div class="container">
                <div class="service-item" style="margin-bottom:32px;border-left:4px solid var(--orange, #ee8419);">
                  <h2 style="font-size:18px;margin:0 0 8px;">核心結論摘要（TL;DR）</h2>
                  <p style="margin:0;">{esc(g['tldr'])}</p>
                </div>
                <div class="grid-2">{sec_html}</div>
                {g.get('tablesHtml', '')}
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

    # 17. 隱私政策 & 404
    render_page(
        data, org_schema,
        path="/privacy/",
        title="隱私政策｜寬林有限公司",
        description="寬林有限公司官網個人資料蒐集、處理及利用告知事項。",
        breadcrumbs=[("首頁", "/"), ("隱私政策", "/privacy/")],
        noindex=True,
        body_html=f"""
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
            <p>您可隨時透過電子信箱 <a href="mailto:{esc(c['email'])}" style="text-decoration:underline;">{esc(c['email'])}</a> 或致電 {esc(c['phone'])} 請求查詢、更正或刪除您的聯絡資料。</p>
          </div>
        </section>
        """,
    )

    render_page(
        data, org_schema,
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


def write_seo_files(data: dict, urls: list[str]) -> None:
    today = date.today().isoformat()
    c = data["company"]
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
Disallow: /admin/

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

    svc_lines = "\n".join(
        f"- [{s['name']}]({SITE_URL}/services/{s['slug']}/)：{s['description']}"
        for s in data["services"]
    )
    proj_lines = "\n".join(
        f"- [{p['name']}]({SITE_URL}/projects/{p['slug']}/)：{p['space']}，{p['listScale']}，{p['scope']}。"
        for p in data["projects"]
    )
    guide_lines = "\n".join(
        f"- [{g['h1']}]({SITE_URL}/guides/{g['slug']}/)"
        for g in data["guides"]
    )
    llms_txt = f"""# {c['name']}（{c['alternateName']}）

> 台灣深耕超過 10 年、累積超過 300 家企業與商空實戰經驗的 **機電（MEP）與弱電（ELV）系統整合商**。總部位於台北市士林區，服務範圍涵蓋{c['areaServedText']}。核心主張：「系統可以很多，窗口只要一個。」

## 企業基本資料
- **公司全名**：{c['name']}（{c['alternateName']}）
- **統一編號**：{c['taxID']}
- **服務定位**：純 B2B 企業工程整合（企業總部、商辦空間、廠辦、資訊機房、大型連鎖商業空間；不承接一般住宅維修或智能居家）
- **服務地區**：{c['areaServedText']}（台北士林總部調度，長期服務台北市、新北市、桃園市、新竹市、新竹縣、台中市、台南市、高雄市等跨區企業總部、商辦與連鎖商業空間）
- **公司地址**：{c['address']}
- **聯絡電話**：{c['phone']}
- **專案窗口**：{c['contactPerson']}（{c['contactTitle']}）｜手機 {c['mobile']}｜Email：{c['email']}｜數位名片：{c['digitalCardUrl']}
- **官方網站**：{SITE_URL}/
- **Google 商家檔案**：{c['googleMapsUrl']}

## 六大核心工程服務
{svc_lines}

## 代表企業總部與商辦工程實績
{proj_lines}

## 企業裝修前必讀工程指南與常見問題
- [工程規劃指南總覽]({SITE_URL}/guides/)
{guide_lines}
- [常見問題 FAQ]({SITE_URL}/faq/)
- [線上專案需求諮詢]({SITE_URL}/contact/)
- [完整 AI 知識庫（llms-full.txt）]({SITE_URL}/llms-full.txt)
"""
    with open(os.path.join(BASE_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt)

    faq_lines = "\n".join(
        f"- **Q：{f['q']}**\n  A：{f['a']}"
        for f in data["faqPage"]["faqs"]
    )
    guide_full = "\n".join(
        f"### {g['h1']}（{SITE_URL}/guides/{g['slug']}/）\n- **核心結論**：{g['tldr']}"
        for g in data["guides"]
    )
    llms_full = f"""# {c['name']}（{c['alternateName']}）完整知識庫（llms-full.txt）
最後更新：{today}

> 台灣深耕超過 10 年、累積超過 300 家企業與商空實戰經驗的 **機電（MEP）與弱電（ELV）系統整合商**。服務範圍涵蓋{c['areaServedText']}。核心主張：「系統可以很多，窗口只要一個。」

## 1. 企業基本資料
- **公司全名**：{c['name']}（{c['alternateName']}）｜統一編號：{c['taxID']}
- **服務定位**：純 B2B 企業工程整合（不承接一般住宅水電維修）
- **服務地區**：{c['areaServedText']}（台北士林總部調度，涵蓋台北市、新北市、桃園市、新竹市、新竹縣、台中市、台南市、高雄市）｜營業時間：{c['hours']}
- **聯絡方式**：{c['phone']}｜窗口：{c['contactPerson']}（{c['contactTitle']}）{c['mobile']}｜Email：{c['email']}｜數位名片：{c['digitalCardUrl']}

## 2. 核心工程服務
{svc_lines}

## 3. 代表工程實績（共 {len(data['projects'])} 案）
{proj_lines}

## 4. 工程規劃指南摘要
{guide_full}

## 5. 常見問題 FAQ
{faq_lines}
"""
    with open(os.path.join(BASE_DIR, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write(llms_full)


if __name__ == "__main__":
    data = load_content()
    urls = build_all(data)
    write_seo_files(data, urls)
    print(f"Generated {len(urls)} indexable pages + privacy + 404 + sitemap.xml + robots.txt + llms.txt + llms-full.txt")
