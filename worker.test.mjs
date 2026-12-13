// node --test worker.test.mjs
import assert from "node:assert/strict"; import { test } from "node:test"; import worker from "./worker.js";
const env = { ASSETS: { fetch: async (r) => new Response("asset " + new URL(r.url).pathname, { headers: { "Content-Type": "text/html" } }) } };
globalThis.fetch = async (r) => new Response("app " + r.method + " " + new URL(r.url).pathname);
const get = async (url, headers = {}, method = "GET") => { const r = await worker.fetch(new Request(url, { method, headers }), env); return [r.status, r.status >= 300 && r.status < 400 ? r.headers.get("Location") : await r.text(), r.headers]; };
const BROWSER = { Accept: "text/html,application/xhtml+xml,*/*;q=0.8", "User-Agent": "Mozilla/5.0" };
test("rx: shells get the script, people get the page", async () => {
  for (const h of [{}, { Accept: "*/*", "User-Agent": "curl/8.7.1" }, { Accept: "*/*", "User-Agent": "Wget/1.21" }, { Accept: "*/*" }, { Accept: "text/html", "User-Agent": "curl/8" }, { Accept: "*/*", "User-Agent": "python-requests/2" }])
    assert.equal((await get("https://rx.pid1.space/", h))[1], "app GET /");
  const [, body, headers] = await get("https://rx.pid1.space/", BROWSER);
  assert.equal(body, "asset /sites/rx/"); assert.equal(headers.get("Cache-Control"), "no-store");
  assert.equal((await get("https://rx.pid1.space/", { Accept: "*/*", "User-Agent": "Googlebot/2.1" }))[1], "asset /sites/rx/");
  for (const p of ["/setup.sh", "/anything", "/.build-id"]) assert.equal((await get("https://rx.pid1.space" + p, BROWSER))[1], "app GET " + p);
});
test("apps keep every path but the landing page", async () => {
  for (const [h, p, m] of [["tsundoku", "/opds/2.0", "GET"], ["tsundoku", "/syncs/progress", "PUT"], ["tsundoku", "/users/auth", "GET"], ["tsundoku", "/library", "GET"], ["scram", "/api/status", "GET"], ["scram", "/.build-id", "GET"], ["reveille", "/last-good.json", "GET"], ["reveille", "/today.txt", "GET"], ["onhold", "/mcp", "POST"], ["onhold", "/webhooks/elevenlabs", "POST"], ["onhold", "/", "POST"]])
    assert.equal((await get(`https://${h}.pid1.space${p}`, {}, m))[1], `app ${m} ${p}`);
  for (const h of ["tsundoku", "scram", "reveille"]) assert.equal((await get(`https://${h}.pid1.space/?fbclid=1`, BROWSER))[1], `asset /sites/${h}/`);
});
test("project sites, Markdown and pid1.space", async () => {
  assert.equal((await get("https://rally.pid1.space/", BROWSER))[1], "asset /sites/rally/");
  assert.equal((await get("https://rally.pid1.space/nope", BROWSER))[0], 404);
  const [, body, headers] = await get("https://rally.pid1.space/", { Accept: "text/markdown, text/html, */*" });
  assert.equal(body, "asset /sites/rally/index.md"); assert.match(headers.get("Content-Type"), /markdown/);
  assert.equal((await get("https://pid1.space/projects", BROWSER))[1], "asset /projects");
  assert.deepEqual((await get("https://pid1.space/tsundoku", BROWSER)).slice(0, 2), [302, "https://tsundoku-app.pid1.space/"]);
  assert.deepEqual((await get("https://pid1.space/sites/rally/", BROWSER)).slice(0, 2), [301, "https://rally.pid1.space/"]);
});
test("recipes has pages of its own", async () => {
  const assets = async (r) => { const p = new URL(r.url).pathname;
    if (p === "/sites/recipes/waffles") return new Response(null, { status: 307, headers: { Location: "/sites/recipes/waffles/" } });
    if (p.includes("nope")) return new Response("no", { status: 404 });
    return new Response("asset " + p, { headers: { "Content-Type": "text/html" } }); };
  const ask = async (path, headers = BROWSER, method = "GET") => worker.fetch(new Request("https://recipes.pid1.space" + path, { headers, method }), { ASSETS: { fetch: assets } });
  assert.equal(await (await ask("/waffles/")).text(), "asset /sites/recipes/waffles/");
  const r = await ask("/waffles?x=1"); assert.equal(r.status, 301); assert.equal(r.headers.get("Location"), "https://recipes.pid1.space/waffles/?x=1");
  const m = await ask("/waffles/", { Accept: "text/markdown, */*" }); assert.equal(await m.text(), "asset /sites/recipes/waffles/index.md"); assert.match(m.headers.get("Content-Type"), /markdown/);
  assert.equal((await ask("/nope/")).status, 404); assert.equal((await ask("/waffles/", BROWSER, "POST")).status, 405);
});
