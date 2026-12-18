export async function onRequest(context) {
  const url = new URL(context.request.url);

  if (url.hostname.toLowerCase() === "jack.kuanlin.tw") {
    const pathname = url.pathname;
    const targetUrl = new URL(url.toString());

    if (pathname === "/" || pathname === "/index.html") {
      targetUrl.pathname = "/jack/";
    } else if (!pathname.startsWith("/jack/")) {
      targetUrl.pathname = `/jack${pathname}`;
    }

    let response = await context.env.ASSETS.fetch(new Request(targetUrl, context.request));

    // Fall back to root assets (e.g. /favicon.ico, /apple-touch-icon.png) if not in /jack/
    if (response.status === 404 && !pathname.startsWith("/jack/")) {
      return context.next();
    }

    if (pathname.endsWith(".vcf")) {
      const headers = new Headers(response.headers);
      headers.set("Content-Type", "text/vcard; charset=utf-8");
      headers.set("Content-Disposition", 'inline; filename="jack.vcf"');
      response = new Response(response.body, {
        status: response.status,
        statusText: response.statusText,
        headers,
      });
    }

    return response;
  }

  return context.next();
}
