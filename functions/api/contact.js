// Cloudflare Pages Function: POST /api/contact
// Pushes structured B2B project inquiries directly to 寬林 LINE AI 助理 (same Messaging API channel as g4ryouo/kuanlinai)
// Required Cloudflare Pages Environment Variables:
//   LINE_CHANNEL_ACCESS_TOKEN  (from kuanlinai Vercel env)
//   LINE_TO_USER_ID            (冠璋的 LINE userId, comma-separated if multiple recipients)

export async function onRequestPost(context) {
  const { request, env } = context;
  const headers = { "Content-Type": "application/json; charset=utf-8" };

  try {
    const formData = await request.formData();

    // Anti-spam Honeypot: bots filling the hidden website_url field get a silent 200 without burning LINE quota
    const honeypot = String(formData.get("website_url") || "").trim();
    if (honeypot) {
      return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
    }

    const company = String(formData.get("company") || "").trim();
    const contact = String(formData.get("contact") || "").trim();
    const email = String(formData.get("email") || "").trim();
    const phone = String(formData.get("phone") || "").trim();
    const spaceType = String(formData.get("space_type") || "").trim();
    const timeline = String(formData.get("timeline") || "").trim();
    const systems = formData.getAll("systems").map(String).filter(Boolean);
    const message = String(formData.get("message") || "").trim();

    if (!company || !contact || !email || !spaceType || !message) {
      return new Response(
        JSON.stringify({ ok: false, error: "請完整填寫必填欄位。" }),
        { status: 400, headers }
      );
    }

    const token = env.LINE_CHANNEL_ACCESS_TOKEN;
    const toRaw = env.LINE_TO_USER_ID || "";
    const recipients = toRaw.split(",").map((s) => s.trim()).filter(Boolean);

    if (!token || recipients.length === 0) {
      return new Response(
        JSON.stringify({ ok: false, error: "LINE_NOT_CONFIGURED" }),
        { status: 503, headers }
      );
    }

    const text = [
      "【寬林官網・新專案諮詢】",
      `公司名稱：${company}`,
      `聯絡人：${contact}`,
      `Email：${email}`,
      phone ? `電話：${phone}` : null,
      `場域類型：${spaceType}`,
      timeline ? `時程／坪數：${timeline}` : null,
      systems.length ? `預計整合項目：${systems.join("、")}` : null,
      "---",
      `需求說明：\n${message}`,
    ]
      .filter(Boolean)
      .join("\n");

    const results = await Promise.all(
      recipients.map((to) =>
        fetch("https://api.line.me/v2/bot/message/push", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            to,
            messages: [{ type: "text", text }],
          }),
        })
      )
    );

    if (results.some((r) => !r.ok)) {
      return new Response(
        JSON.stringify({ ok: false, error: "LINE 推播失敗，請稍後再試。" }),
        { status: 502, headers }
      );
    }

    return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
  } catch (err) {
    return new Response(
      JSON.stringify({ ok: false, error: "伺服器處理異常。" }),
      { status: 500, headers }
    );
  }
}
