export function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    },
  });
}

function timingSafeEqual(a, b) {
  const enc = new TextEncoder();
  const ba = enc.encode(String(a || ""));
  const bb = enc.encode(String(b || ""));
  if (ba.length !== bb.length) return false;
  let diff = 0;
  for (let i = 0; i < ba.length; i++) diff |= ba[i] ^ bb[i];
  return diff === 0;
}

export function requireAuth(request, env) {
  const expected = env.ADMIN_PASSWORD;
  if (!expected) {
    return json({ ok: false, error: "ADMIN_PASSWORD_NOT_SET", message: "尚未在 Cloudflare Pages 設定 ADMIN_PASSWORD 環境變數" }, 503);
  }
  const provided = request.headers.get("X-Admin-Password") || "";
  if (!provided || !timingSafeEqual(provided, expected)) {
    return json({ ok: false, error: "UNAUTHORIZED", message: "後台密碼錯誤" }, 401);
  }
  return null;
}

export function githubConfig(env) {
  const token = env.GITHUB_TOKEN;
  const repo = env.GITHUB_REPO || "g4ryouo/kuanlin";
  const branch = env.GITHUB_BRANCH || "main";
  return { token, repo, branch };
}

export async function ghFetch(path, token, options = {}) {
  const res = await fetch(`https://api.github.com${path}`, {
    ...options,
    headers: {
      Authorization: `Bearer ${token}`,
      Accept: "application/vnd.github+json",
      "User-Agent": "kuanlin-admin-cms",
      "X-GitHub-Api-Version": "2022-11-28",
      ...(options.headers || {}),
    },
  });
  const text = await res.text();
  let data = null;
  try { data = JSON.parse(text); } catch { data = { raw: text }; }
  return { ok: res.ok, status: res.status, data };
}

export function utf8ToBase64(str) {
  const bytes = new TextEncoder().encode(str);
  let binary = "";
  const chunkSize = 0x8000;
  for (let i = 0; i < bytes.length; i += chunkSize) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunkSize));
  }
  return btoa(binary);
}

export function base64ToUtf8(b64) {
  const clean = b64.replace(/\s+/g, "");
  const binary = atob(clean);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
  return new TextDecoder().decode(bytes);
}
