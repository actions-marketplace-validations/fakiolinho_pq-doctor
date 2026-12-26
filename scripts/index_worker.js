const ORG = "postquantumindex.org";
const VIEW_PREFIX = "views:";

async function handleApi(request, env, url) {
  if (url.pathname === "/api/view" && request.method === "POST") {
    if (!env.PQ_INDEX_VIEWS) return Response.json({ ok: false }, { status: 503 });
    let body = null;
    try {
      body = await request.json();
    } catch (e) {
      return Response.json({ ok: false, error: "invalid json" }, { status: 400 });
    }
    const product = String((body && body.product) || "").toLowerCase();
    if (!/^[a-z0-9][a-z0-9-]{0,63}$/.test(product)) {
      return Response.json({ ok: false, error: "invalid product" }, { status: 400 });
    }
    const key = VIEW_PREFIX + product;
    const current = parseInt((await env.PQ_INDEX_VIEWS.get(key)) || "0", 10) || 0;
    const next = current + 1;
    await env.PQ_INDEX_VIEWS.put(key, String(next));
    return Response.json({ ok: true, product, views: next }, {
      headers: { "Cache-Control": "no-store" },
    });
  }
  if (url.pathname === "/api/most-viewed" && request.method === "GET") {
    if (!env.PQ_INDEX_VIEWS) {
      return Response.json({ products: [] }, { headers: { "Cache-Control": "no-store" } });
    }
    const listed = await env.PQ_INDEX_VIEWS.list({ prefix: VIEW_PREFIX, limit: 1000 });
    const rows = await Promise.all(
      (listed.keys || []).map(async (item) => ({
        id: item.name.slice(VIEW_PREFIX.length),
        views: parseInt((await env.PQ_INDEX_VIEWS.get(item.name)) || "0", 10) || 0,
      }))
    );
    rows.sort((a, b) => b.views - a.views || a.id.localeCompare(b.id));
    return Response.json({ products: rows.slice(0, 50) }, {
      headers: { "Cache-Control": "public, max-age=300" },
    });
  }
  if (url.pathname.startsWith("/api/")) {
    return Response.json({ error: "not found" }, { status: 404 });
  }
  return null;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const legacyPrefix = "/pq-index";
    if (
      url.hostname === "postquantumindex.com" ||
      url.hostname === "www.postquantumindex.com" ||
      url.hostname === `www.${ORG}`
    ) {
      url.protocol = "https:";
      url.hostname = ORG;
      if (url.pathname === legacyPrefix || url.pathname.startsWith(`${legacyPrefix}/`)) {
        url.pathname = url.pathname.slice(legacyPrefix.length) || "/";
      }
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === legacyPrefix || url.pathname === `${legacyPrefix}/`) {
      url.pathname = "/";
      return Response.redirect(url.toString(), 301);
    }
    const rollingAliases = {
      "/arch-linux/latest/": "/arch-linux/rolling/",
      "/wolfi/latest/": "/wolfi/rolling/",
    };
    for (const [from, to] of Object.entries(rollingAliases)) {
      if (url.pathname === from.slice(0, -1) || url.pathname === from) {
        url.pathname = to;
        return Response.redirect(url.toString(), 301);
      }
    }
    if (url.pathname.startsWith(`${legacyPrefix}/`)) {
      url.pathname = url.pathname.slice(legacyPrefix.length);
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname.startsWith("/api/")) {
      const apiResponse = await handleApi(request, env, url);
      if (apiResponse) return apiResponse;
    }
    const response = await env.ASSETS.fetch(request);
    const contentType = response.headers.get("content-type") || "";
    const headers = new Headers(response.headers);
    headers.set("X-Content-Type-Options", "nosniff");
    headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
    headers.set("Permissions-Policy", "geolocation=(), microphone=(), camera=()");
    if (
      url.pathname.startsWith("/data/") ||
      ["/llms.txt", "/llms-full.txt", "/robots.txt", "/sitemap.xml", "/manifest.webmanifest", "/.well-known/security.txt"].includes(url.pathname)
    ) {
      headers.set("Access-Control-Allow-Origin", "*");
    }
    if (contentType.includes("text/html")) {
      headers.set("Cache-Control", "no-cache");
      headers.append("Link", '<https://postquantumindex.org/llms.txt>; rel="llms"; type="text/plain"');
      headers.append("Link", '<https://postquantumindex.org/data/v1/index.json>; rel="alternate"; type="application/json"');
    } else if (url.pathname === "/llms.txt" || url.pathname === "/llms-full.txt") {
      headers.set("Cache-Control", "public, max-age=3600");
    }
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers,
    });
  },
};
