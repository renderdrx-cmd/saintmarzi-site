export default {
  async fetch(request, env) {
    const response = await env.ASSETS.fetch(request);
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
  },
};
