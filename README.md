# 寬林有限公司（KUANLIN）官方網站

企業總部・商辦空間｜機電（MEP）與弱電（ELV）系統整合官網。

## 設計與技術架構
- **視覺模型**：Vercel 建築線框網格（1px Hairline Grid）× 寬林品牌識別（深藍 `#123046` ＋ 克制寬林橘 `#EE8419`）
- **互動規範**：遵循 `aiforui.dev/skills`（`emil-design-eng`），零泛用 AI 模板元素，完整支援鍵盤操作與 `prefers-reduced-motion`
- **技術棧**：純靜態語意 HTML / CSS / Vanilla JS（零框架依賴、極速 LCP、直接部署 Cloudflare Pages）
- **SEO 與追蹤**：全站獨立 Meta、Canonical、Open Graph、JSON-LD（`Organization`、`WebSite`、`BreadcrumbList`、`Service`、`FAQPage`）、`sitemap.xml`、`robots.txt`、GA4 事件埋點（`cta_click`、`contact_click`、`form_start`、`generate_lead`）

## 如何更新內容與 GA4
1. 編輯 `build_site.py`（填入 `GA4_ID = "G-XXXXXXXXXX"` 或更新頁面內容）
2. 執行 `python build_site.py` 重新產出全站靜態頁與 `sitemap.xml`
3. 推送至 GitHub `main` 分支，Cloudflare Pages 將自動部署至 `https://www.kuanlin.tw`
