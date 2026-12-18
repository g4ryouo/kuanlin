import { json, requireAuth, githubConfig, ghFetch, utf8ToBase64, base64ToUtf8 } from "./_auth.js";

export async function onRequestGet({ request, env }) {
  const authErr = requireAuth(request, env);
  if (authErr) return authErr;

  const { token, repo, branch } = githubConfig(env);
  if (!token) {
    return json({ ok: false, error: "GITHUB_TOKEN_NOT_SET", message: "尚未在 Cloudflare Pages 設定 GITHUB_TOKEN" }, 503);
  }

  const res = await ghFetch(`/repos/${repo}/contents/content.json?ref=${encodeURIComponent(branch)}`, token);
  if (!res.ok) {
    return json({ ok: false, error: "GITHUB_READ_FAILED", status: res.status, message: res.data?.message || "讀取 content.json 失敗" }, 502);
  }

  try {
    const content = JSON.parse(base64ToUtf8(res.data.content));
    return json({
      ok: true,
      sha: res.data.sha,
      content,
      hasAi: Boolean(env.GEMINI_API_KEY),
    });
  } catch (err) {
    return json({ ok: false, error: "INVALID_CONTENT_JSON", message: String(err) }, 500);
  }
}

export async function onRequestPost({ request, env }) {
  const authErr = requireAuth(request, env);
  if (authErr) return authErr;

  const { token, repo, branch } = githubConfig(env);
  if (!token) {
    return json({ ok: false, error: "GITHUB_TOKEN_NOT_SET", message: "尚未在 Cloudflare Pages 設定 GITHUB_TOKEN" }, 503);
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "BAD_JSON", message: "請求格式錯誤" }, 400);
  }

  if (!body || typeof body.content !== "object") {
    return json({ ok: false, error: "MISSING_CONTENT", message: "缺少 content 內容" }, 400);
  }

  // Always fetch latest sha to prevent conflict
  let sha = body.sha;
  const latest = await ghFetch(`/repos/${repo}/contents/content.json?ref=${encodeURIComponent(branch)}`, token);
  if (latest.ok && latest.data?.sha) sha = latest.data.sha;

  const pretty = JSON.stringify(body.content, null, 2) + "\n";
  const commitMsg = (body.message || "Update content.json via Kuanlin Admin").slice(0, 120);

  const putRes = await ghFetch(`/repos/${repo}/contents/content.json`, token, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      message: commitMsg,
      content: utf8ToBase64(pretty),
      sha,
      branch,
    }),
  });

  if (!putRes.ok) {
    return json({ ok: false, error: "GITHUB_WRITE_FAILED", status: putRes.status, message: putRes.data?.message || "寫入 GitHub 失敗" }, 502);
  }

  return json({
    ok: true,
    sha: putRes.data?.content?.sha,
    commitUrl: putRes.data?.commit?.html_url,
    message: "已儲存至 GitHub，網站將於約 1 分鐘內自動重建並上線。",
  });
}
