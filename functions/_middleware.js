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

    // Fall back to root assets (e.g. /favicon.ico, /favicon-48.png, /apple-touch-icon.png) if not in /jack/
    if (response.status === 404 && !pathname.startsWith("/jack/")) {
      return context.next();
    }

    const headers = new Headers(response.headers);
    if (pathname.endsWith(".vcf")) {
      headers.set("Content-Type", "text/vcard; charset=utf-8");
      headers.set("Content-Disposition", 'inline; filename="jack.vcf"');
    } else if (pathname === "/llms.txt" || pathname === "/robots.txt") {
      headers.set("Content-Type", "text/plain; charset=utf-8");
      headers.set("Cache-Control", "public, max-age=3600");
    } else if (pathname === "/sitemap.xml") {
      headers.set("Content-Type", "application/xml; charset=utf-8");
      headers.set("Cache-Control", "public, max-age=3600");
    } else if (/\.(png|webp|jpg|jpeg|svg|ico)$/i.test(pathname)) {
      headers.set("Cache-Control", "public, max-age=31536000, immutable");
    }

    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers,
    });
  }

  return context.next();
}
