import { json, requireAuth, githubConfig, ghFetch } from "./_auth.js";

export async function onRequestPost({ request, env }) {
  const authErr = requireAuth(request, env);
  if (authErr) return authErr;

  const { token, repo, branch } = githubConfig(env);
  if (!token) {
    return json({ ok: false, error: "GITHUB_TOKEN_NOT_SET", message: "尚未設定 GITHUB_TOKEN" }, 503);
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "BAD_JSON", message: "請求格式錯誤" }, 400);
  }

  const rawPath = String(body.path || "").replace(/^\/+/, "");
  const base64 = String(body.base64 || "").replace(/^data:image\/[a-z+]+;base64,/i, "").replace(/\s+/g, "");

  if (!/^assets\/img\/(projects|services|clients)\/[a-z0-9][a-z0-9_-]*\.(webp|png|jpg|jpeg)$/i.test(rawPath)) {
    return json({ ok: false, error: "INVALID_PATH", message: "圖片路徑格式不合法，僅允許 assets/img/(projects|services|clients)/*.webp" }, 400);
  }
  if (!base64 || base64.length > 6_000_000) {
    return json({ ok: false, error: "INVALID_IMAGE", message: "圖片內容無效或超過大小上限" }, 400);
  }

  // Check if file already exists to get sha
  let sha;
  const existing = await ghFetch(`/repos/${repo}/contents/${rawPath}?ref=${encodeURIComponent(branch)}`, token);
  if (existing.ok && existing.data?.sha) sha = existing.data.sha;

  const payload = {
    message: (body.message || `Upload ${rawPath} via Kuanlin Admin [skip ci]`).slice(0, 120),
    content: base64,
    branch,
  };
  if (sha) payload.sha = sha;

  const putRes = await ghFetch(`/repos/${repo}/contents/${rawPath}`, token, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!putRes.ok) {
    return json({ ok: false, error: "UPLOAD_FAILED", status: putRes.status, message: putRes.data?.message || "圖片上傳失敗" }, 502);
  }

  return json({
    ok: true,
    url: `/${rawPath}`,
    sha: putRes.data?.content?.sha,
  });
}
