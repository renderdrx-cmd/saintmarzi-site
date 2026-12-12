function sendHtml(response) {
  const type = response.headers.get("content-type") || "";
  if (!type.includes("text/html")) {
    return response;
  }
  // no-transform asks the edge not to rewrite the page, which keeps its own
  // analytics snippet out of this site.
  const out = new Response(response.body, response);
  out.headers.set("cache-control", "no-transform");
  out.headers.set("x-content-type-options", "nosniff");
  return out;
}

function asset(url, path, request, env) {
  const next = new URL(url);
  next.pathname = path;
  return env.ASSETS.fetch(new Request(next.toString(), { method: request.method, headers: request.headers }));
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    const readable = request.method === "GET" || request.method === "HEAD";
    let response;

    if (readable && path !== "/" && !/\.[^/]+$/.test(path)) {
      // pretty address: /privacy serves /privacy.html
      response = await asset(url, path.replace(/\/+$/, "") + ".html", request, env);
      if (!response.ok) {
        response = await asset(url, path, request, env);
      }
    } else {
      response = await env.ASSETS.fetch(request);
    }

    if (response.status === 404) {
      const missing = await asset(url, "/404.html", request, env);
      if (missing.ok) {
        const out = new Response(missing.body, { status: 404, headers: missing.headers });
        out.headers.set("content-type", "text/html; charset=utf-8");
        return sendHtml(out);
      }
    }

    return sendHtml(response);
  },
};
