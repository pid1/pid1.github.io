// pid1.space and the project sites (<name>.pid1.space) are one Worker and one asset bundle.
// pid1.space is the bundle's root. Each project site is generated into sites/<slug>/ (see
// projects/README.md) and served at the root of its own hostname.
//
// Some projects already run on their hostname. For those, this Worker is a route in front of the
// app's custom domain: it answers "/" and the landing page's own files, and hands every other
// request to the app untouched with fetch(request).

const PROJECTS = new Set(["rally", "rxd", "tattoo", "asl-tts-ng", "asterism", "tsundoku", "scram", "reveille", "rx", "onhold", "pl2303g-macos-userspace-driver", "hotrodryk"]);
const IN_FRONT_OF_APP = new Set(["tsundoku", "scram", "reveille", "rx", "onhold"]);

// Short links on pid1.space to the running apps. (/rx and /reveille are redirect rules on the zone.)
const SHORT_LINKS = { "/tsundoku": "https://tsundoku-app.pid1.space/", "/scram": "https://scram-app.pid1.space/" };

const LANDING_FILES = new Set(["/index.md", "/llms.txt", "/robots.txt", "/sitemap.xml", "/share.png", "/apple-touch-icon.png"]);
const CONTENT_SIGNAL = "search=yes, ai-input=yes, ai-train=yes"; // keep in step with robots.txt
const CRAWLER = /bot\b|crawler|spider|slurp|facebookexternalhit|preview/i;

// q for a media type: an exact range, else type/*, else */*; 0 when absent.
function quality(accept, type) {
  const ranges = accept.toLowerCase().split(",").map((r) => {
    const [name, ...params] = r.split(";").map((s) => s.trim());
    const q = params.find((p) => p.startsWith("q="));
    return [name, q ? Number(q.slice(2)) || 0 : 1];
  });
  const find = (n) => ranges.find(([name]) => name === n)?.[1];
  return find(type) ?? find(`${type.split("/")[0]}/*`) ?? find("*/*") ?? 0;
}

const named = (accept, type) => accept.toLowerCase().includes(type);

export function wantsMarkdown(accept) {
  return named(accept, "text/markdown") && quality(accept, "text/markdown") >= quality(accept, "text/html");
}

// rx.pid1.space is piped into a root shell, so the script is the default there: only a request
// that names HTML or Markdown, or a crawler, gets the landing page. curl and wget send */*.
export function wantsPage(request) {
  const accept = request.headers.get("Accept") || "";
  const agent = request.headers.get("User-Agent") || "";
  if (/^(curl|wget)\b/i.test(agent)) return false;
  return named(accept, "text/html") || named(accept, "text/markdown") || CRAWLER.test(agent);
}

function isLanding(slug, request, url) {
  if (request.method !== "GET" && request.method !== "HEAD") return false;
  if (url.pathname === "/") return slug !== "rx" || wantsPage(request);
  return LANDING_FILES.has(url.pathname) || url.pathname.startsWith("/assets/");
}

async function landing(slug, request, env, url) {
  const asset = (path) => env.ASSETS.fetch(new Request(new URL(`/sites/${slug}${path}`, "https://pid1.space"), request));
  const home = url.pathname === "/";
  const markdown = url.pathname === "/index.md" || (home && wantsMarkdown(request.headers.get("Accept") || ""));
  const response = await asset(markdown ? "/index.md" : url.pathname);
  if (!home && !markdown) return response;
  const headers = new Headers(response.headers);
  if (home) headers.set("Vary", slug === "rx" ? "Accept, User-Agent" : "Accept");
  if (slug === "rx" && home) headers.set("Cache-Control", "no-store"); // never let a cache hand this page to a shell
  if (markdown) {
    headers.set("Content-Type", "text/markdown; charset=utf-8");
    headers.set("Content-Signal", CONTENT_SIGNAL);
    headers.set("Link", `<${url.origin}/>; rel="canonical"`);
  } else {
    headers.set("Link", '</index.md>; rel="alternate"; type="text/markdown"');
  }
  return new Response(response.body, { status: response.status, headers });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const slug = url.hostname.endsWith(".pid1.space") ? url.hostname.slice(0, -".pid1.space".length) : "";

    if (PROJECTS.has(slug)) {
      if (isLanding(slug, request, url)) return landing(slug, request, env, url);
      if (IN_FRONT_OF_APP.has(slug)) return fetch(request);
      if (url.pathname === "/index.html") return Response.redirect(`${url.origin}/`, 301);
      return new Response("Not found. The page is at " + url.origin + "/\n", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8" } });
    }

    const short = SHORT_LINKS[url.pathname.replace(/\/$/, "")];
    if (short) return Response.redirect(short, 302);
    // The project sites live on their own hosts; never serve them twice.
    const twin = url.pathname.match(/^\/sites\/([a-z0-9-]+)(\/.*)?$/);
    if (twin && PROJECTS.has(twin[1])) return Response.redirect(`https://${twin[1]}.pid1.space${twin[2] || "/"}`, 301);
    return env.ASSETS.fetch(request);
  },
};
