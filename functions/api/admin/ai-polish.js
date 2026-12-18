import { json, requireAuth } from "./_auth.js";

export async function onRequestPost({ request, env }) {
  const authErr = requireAuth(request, env);
  if (authErr) return authErr;

  const apiKey = env.GEMINI_API_KEY;
  if (!apiKey) {
    return json({
      ok: false,
      error: "GEMINI_API_KEY_NOT_SET",
      message: "尚未在 Cloudflare Pages 設定 GEMINI_API_KEY，設定完成即可使用一鍵 AI 潤稿。",
    }, 503);
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "BAD_JSON", message: "請求格式錯誤" }, 400);
  }

  const mode = body.mode || "text";
  const input = body.input || {};

  let prompt = "";
  if (mode === "project") {
    prompt = `你是台灣資深 B2B 機電（MEP）與弱電（ELV）系統整合官網主編，負責為「寬林有限公司（KUANLIN）」撰寫官網工程實績文案。
品牌風格：克制、精準、專業工程師語氣，不浮誇、不使用空泛行銷詞，強調單一窗口介面整合、施工工藝、測試報告與 As-built 竣工圖交付，服務範圍北北桃竹。

請根據以下專案草稿，回傳嚴格的 JSON 物件（不要 markdown code fence），欄位包含：
- "title": SEO 頁面標題（22–32字，結尾「｜寬林有限公司」）
- "description": SEO Meta Description（55–78字，含場域規模與整合系統重點）
- "bg": 專案背景與介面挑戰（60–110字，清楚說明業主痛點與工程難度）
- "sol": 系統整合方式與成果（60–110字，說明寬林如何以單一窗口解決並交付）

專案草稿：
公司／案場名稱：${input.name || ""}
場域類型：${input.space || ""}
空間規模：${input.scale || ""}
整合範圍：${input.scope || ""}
現有背景草稿：${input.bg || ""}
現有解法草稿：${input.sol || ""}
補充筆記：${input.notes || ""}`;
  } else {
    prompt = `你是台灣資深 B2B 機電（MEP）與弱電（ELV）系統整合官網主編，為「寬林有限公司（KUANLIN）」潤飾官網文案。
風格要求：繁體中文（台灣用語）、專業克制、精準具體、適合企業總務／IT 主管／室內設計師閱讀。不要加多餘開頭或解釋，直接回傳潤飾後的純文字結果。

欄位用途：${input.fieldLabel || "官網文案"}
原始文字或口語筆記：
${input.text || ""}`;
  }

  const model = env.GEMINI_MODEL || "gemini-2.5-flash";
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;

  const payload = {
    contents: [{ role: "user", parts: [{ text: prompt }] }],
    generationConfig: {
      temperature: 0.4,
      ...(mode === "project" ? { responseMimeType: "application/json" } : {}),
    },
  };

  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await res.json().catch(() => null);
  if (!res.ok) {
    return json({
      ok: false,
      error: "GEMINI_ERROR",
      message: data?.error?.message || `Gemini API 錯誤 (${res.status})`,
    }, 502);
  }

  const rawText = data?.candidates?.[0]?.content?.parts?.[0]?.text || "";
  if (mode === "project") {
    try {
      const cleaned = rawText.replace(/^```json\s*/i, "").replace(/```\s*$/, "").trim();
      const parsed = JSON.parse(cleaned);
      return json({ ok: true, result: parsed });
    } catch {
      return json({ ok: false, error: "PARSE_ERROR", message: "AI 回傳格式解析失敗，請再試一次" }, 502);
    }
  }

  return json({ ok: true, text: rawText.trim() });
}
