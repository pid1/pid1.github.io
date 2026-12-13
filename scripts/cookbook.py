#!/usr/bin/env python3
"""Build recipes.pid1.space from the family cookbook: a home page to browse and one page per recipe.

    scripts/cookbook.py projects/recipes dist/sites/recipes [--fetch]

--fetch takes recipes.md from pid1/recipes first and falls back to the copy here when that fails, so
a deploy always has the newest recipes and never depends on GitHub being up. build.sh runs it, and
.github/workflows/recipes.yml redeploys when recipes.md has changed.

projects/recipes/ holds recipes.md, site.json (words and notes), theme.css (made by the plugin's
cygnus-project-sites skill) and assets/. Standard library only.
"""
import hashlib
import html
import json
import pathlib
import re
import shutil
import sys
import unicodedata
import urllib.request

RAW = "https://raw.githubusercontent.com/pid1/recipes/main/recipes.md"
REPO = "https://github.com/pid1/recipes"
PDF = REPO + "/releases/latest/download/recipes.pdf"
SITE = "https://recipes.pid1.space/"
ME = {"@type": "Person", "@id": "https://pid1.space/#me", "name": "Jonathan Roemer", "url": "https://pid1.space/"}
FONTS = ("https://fonts.googleapis.com/css2?family=Nunito:wght@600..900&family=Archivo:wdth,wght@100..125,500..800"
         "&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap")
e = html.escape


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def inline(text):
    """Escaped text with Markdown's _emphasis_ and **bold**."""
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(text, quote=False))
    return re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"<em>\1</em>", text)


def plain(text):
    return re.sub(r"\*\*(.+?)\*\*|(?<!\w)_(.+?)_(?!\w)", lambda m: m.group(1) or m.group(2), text)


def parse(source):
    """[{name, slug, course, notes, yield, groups: [(heading, [item])], steps}] in book order."""
    recipes, course, r, part = [], None, None, None
    for line in source.splitlines():
        text = line.strip()
        if line.startswith("# "):
            course = text[2:].strip()
        elif line.startswith("## "):
            r = {"name": text[3:].strip(), "course": course, "notes": [], "yield": None, "groups": [], "steps": []}
            r["slug"], part = slugify(r["name"]), "notes"
            recipes.append(r)
        elif not text or r is None:
            continue
        elif m := re.fullmatch(r"\**(Ingredients|Instructions)\**:?\**", text):
            part = m.group(1).lower()
        elif part == "notes":
            # "Makes 8 tacos." is the yield, wherever it sits in the note.
            for s in re.split(r"(?<=[.!])\s+", text):
                if not r["yield"] and re.match(r"(Makes|Serves)\b", s):
                    r["yield"] = s.rstrip(".")
                else:
                    r["notes"].append(s)
        elif part == "ingredients":
            if text.startswith(("- ", "* ")):
                if not r["groups"]:
                    r["groups"].append((None, []))
                r["groups"][-1][1].append(text[2:].strip())
            else:
                r["groups"].append((text.strip("_*: "), []))
        elif m := re.match(r"\d+[.)]\s+(.*)", text):
            r["steps"].append(m.group(1))
        elif r["steps"]:
            r["steps"][-1] += " " + text
    bad = [x["name"] for x in recipes if not x["course"] or not x["steps"] or not any(i for _, i in x["groups"])]
    if bad or len({x["slug"] for x in recipes}) != len(recipes):
        sys.exit(f"cookbook: can't read these recipes, or two share a name: {', '.join(bad) or 'duplicate names'}")
    return recipes


class Book:
    def __init__(self, folder, source):
        self.dir, self.site = folder, json.loads((folder / "site.json").read_text(encoding="utf-8"))["cookbook"]
        self.recipes = parse(source)
        self.courses = list(dict.fromkeys(r["course"] for r in self.recipes))
        for r in self.recipes:
            r["note"] = self.site["notes"].get(r["slug"], " ".join(r["notes"]))
            r["items"] = [i for _, g in r["groups"] for i in g]
        self.css = (folder / "theme.css").read_text(encoding="utf-8") + (folder / "cookbook.css").read_text(encoding="utf-8")
        self.icons = {p.stem: re.search(r"<svg[^>]*>(.*)</svg>", p.read_text(encoding="utf-8"), re.S).group(1) for p in (folder / "icons").glob("*.svg")}

    def icon(self, name):
        return (f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + re.sub(r"<!--.*?-->|\s+", lambda m: "" if m.group().startswith("<!") else " ", self.icons[name]).strip() + "</svg>")

    def count(self, r):
        n, m = len(r["items"]), len(r["steps"])
        return f"{n} ingredients, {m} step{'s' if m != 1 else ''}"

    def describe(self, r):
        """A meta description from what the recipe says: its note, its yield and what goes in it."""
        head = re.sub(r"\s*\(.*?\)", "", plain(r["note"])).rstrip(".!")
        text = f"{r['name']} recipe. " + (head + ". " if head else "") + (r["yield"] + ". " if r["yield"] else "")
        tail = f"{self.count(r)}, and no story to scroll past."
        if len(text) + len(tail) > 158:
            text = f"{r['name']} recipe. " + (r["yield"] + ". " if r["yield"] else "")
        return (text + tail)[:160]

    def tip(self, cls="support"):
        return (f'<a class="{cls}" href="https://ko-fi.com/pid1" rel="me noopener">{self.icon("coffee")}<span><b>{e(self.site["tip"]["label"])}</b>'
                "<small>ko-fi.com/pid1</small></span></a>")

    def jar(self, heading, line):
        return (f'<section class="jar" aria-labelledby="jar-h"><div class="wrap"><div>{self.icon("coffee")}</div><div><h2 id="jar-h">{e(heading)}</h2><p>{e(line)}</p></div>'
                f'<a class="cta" href="https://ko-fi.com/pid1" rel="me noopener">{e(self.site["tip"]["button"])}</a></div></section>')

    def page(self, *, path, title, description, body, graph, script="", up=""):
        url = SITE + path
        ld = json.dumps({"@context": "https://schema.org", "@graph": [ME, {"@type": "WebSite", "@id": SITE + "#site", "url": SITE, "name": "Recipes", "publisher": {"@id": ME["@id"]}}, *graph]}, ensure_ascii=False).replace("</", "<\\/")
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="{url}index.md">
<link rel="icon" href="{up}assets/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta property="og:type" content="{'article' if path else 'website'}"><meta property="og:site_name" content="Recipes">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Recipes: a family cookbook with no life stories">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark"><meta name="theme-color" content="{self.site['theme_color']}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{e(FONTS)}">
<style>{self.css}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><a class="brand" href="{up or './'}"><img src="{up}assets/mark.svg" alt="" width="34" height="34"><span class="wordmark">Recipes</span></a>
<nav aria-label="Main"><a href="{up}#recipes">All recipes</a><a href="{up}#downloads">Downloads</a><a href="{REPO}">GitHub</a><a class="nav-cta" href="https://ko-fi.com/pid1" rel="me noopener">Tip jar</a></nav></div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap">{self.tip()}<ul><li><a href="{PDF}">PDF</a></li><li><a href="{REPO}">Source</a></li><li><a href="{REPO}/releases">Past editions</a></li><li><a href="https://pid1.space/projects">More projects</a></li></ul>
<p>Recipes is made by <a href="https://pid1.space/">Jonathan Roemer</a>. Open source, BSD 3-Clause.</p></div></footer>
{script}</body>
</html>
"""

    def card(self, r, up=""):
        blurb = plain(r["note"]) or (r["yield"] + "." if r["yield"] else "")
        short = re.split(r"(?<=[.!])\s", blurb)[0] if len(blurb) > 110 else blurb
        find = e(" ".join([r["name"], r["course"], *r["items"]]).lower())
        return (f'<li data-find="{find}"><a href="{up}{r["slug"]}/"><b>{e(r["name"])}</b>' + (f"<span>{e(short)}</span>" if short else "") + f"<small>{self.count(r)}</small></a></li>")

    def home(self):
        s, n = self.site, len(self.recipes)
        feature = next(r for r in self.recipes if r["slug"] == s["feature"])
        chips = "".join(f'<li><a href="#{slugify(c)}">{e(c)}</a></li>' for c in self.courses)
        groups = ""
        for c in self.courses:
            rs = [r for r in self.recipes if r["course"] == c]
            groups += f'<section class="course" id="{slugify(c)}"><h3>{self.icon(s["course_icons"].get(c, "utensils"))}{e(c)}</h3><ul class="recipes">{"".join(self.card(r) for r in rs)}</ul></section>'
        faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{e(q["q"])}{self.icon("chevron-down")}</summary><p>{e(q["a"])}</p></details>' for i, q in enumerate(s["faq"]))
        downs = "".join(f'<li><a href="{e(d["url"])}">{self.icon(d["icon"])}<span><b>{e(d["title"])}</b><span>{e(d["line"])}</span></span></a></li>' for d in s["downloads"])
        body = f"""<header class="hero"><div class="hero-art"><img src="assets/hero.svg" alt=""></div><div class="wrap"><div>
<h1>{e(s['h1'])}</h1><p class="intro">{e(s['intro'].format(n=n))}</p>
<form class="find" role="search" hidden><label for="q">Find a recipe or an ingredient</label><div>{self.icon('search')}<input id="q" type="search" placeholder="Try pecans, or chicken" autocomplete="off" enterkeyhint="search"></div></form>
<div class="ctas"><a class="cta" href="#recipes">Browse all {n}</a><a class="cta quiet" href="{PDF}">{self.icon('download')}Download the PDF</a></div></div>
<div class="hero-figure"><a class="paper" href="{feature['slug']}/"><span class="ptitle">{e(feature['name'])}</span><ul>{''.join(f'<li>{inline(i)}</li>' for i in feature['items'][:7])}</ul><span class="go">Get the recipe{self.icon('arrow-right')}</span></a></div></div></header>
<div id="recipes" class="browse"><nav class="chips" aria-label="Courses"><div class="wrap"><ul>{chips}</ul></div></nav>
<div class="wrap"><h2>{e(s['browse_heading'])}</h2><p class="found" role="status"></p>{groups}</div></div>
{self.jar(s['tip']['heading'], s['tip']['line'])}
<section class="alt" id="downloads"><div class="wrap"><h2>{e(s['downloads_heading'])}</h2><p class="lede">{e(s['downloads_lede'])}</p><ul class="kin">{downs}</ul></div></section>
<section id="faq"><div class="wrap"><h2>Questions people ask</h2><div class="faq">{faq}</div></div></section>"""
        graph = [{"@type": "CollectionPage", "@id": SITE + "#webpage", "url": SITE, "name": s["title"], "description": s["description"], "inLanguage": "en-US", "isPartOf": {"@id": SITE + "#site"}, "about": {"@id": SITE + "#book"},
                  "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}{r['slug']}/", "name": r["name"]} for i, r in enumerate(self.recipes, 1)]}},
                 {"@type": "Book", "@id": SITE + "#book", "name": "Recipes", "url": SITE, "description": s["definition"], "bookFormat": "https://schema.org/EBook", "inLanguage": "en-US", "isAccessibleForFree": True, "license": "https://opensource.org/license/bsd-3-clause", "author": {"@id": ME["@id"]}},
                 {"@type": "FAQPage", "@id": SITE + "#faq", "mainEntity": [{"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in s["faq"]]}]
        return self.page(path="", title=s["title"], description=s["description"], body=body, graph=graph, script=FIND_JS)

    def recipe(self, i):
        r, s = self.recipes[i], self.site
        mates = [x for x in self.recipes if x["course"] == r["course"] and x is not r]
        at = sum(x["course"] == r["course"] for x in self.recipes[:i])
        more = (mates[at:] + mates[:at])[:4]
        groups, k = "", 0
        for head, items in r["groups"]:
            rows = ""
            for item in items:
                k += 1
                rows += f'<li><label for="i{k}"><input type="checkbox" id="i{k}"><span>{inline(item)}</span></label></li>'
            groups += (f"<h3>{e(head)}</h3>" if head else "") + f"<ul>{rows}</ul>"
        steps = "".join(f"<li><p>{inline(x)}</p></li>" for x in r["steps"])
        facts = (f'<li>{self.icon("users")}{e(r["yield"])}</li>' if r["yield"] else "") + f'<li>{self.icon("list-checks")}{self.count(r)}</li>'
        url = f"{SITE}{r['slug']}/"
        body = f"""<article class="recipe"><header class="dish"><div class="wrap"><nav aria-label="Breadcrumb"><ol><li><a href="../">Recipes</a></li><li><a href="../#{slugify(r['course'])}">{e(r['course'])}</a></li></ol></nav>
<h1>{e(r['name'])}</h1>{f'<p class="intro">{inline(r["note"])}</p>' if r['note'] else ''}<ul class="facts">{facts}</ul>
<div class="tools" hidden><button type="button" id="print">{self.icon('printer')}Print</button><button type="button" id="awake" aria-pressed="false" hidden>{self.icon('sun')}<span>Keep screen on</span></button></div></div></header>
<div class="wrap cook"><section class="ings" aria-labelledby="ing-h"><h2 id="ing-h">Ingredients</h2>{groups}</section><section class="how" aria-labelledby="how-h"><h2 id="how-h">Instructions</h2><ol>{steps}</ol>
<p class="src"><a href="{REPO}/commits/main/recipes.md">How the cookbook has changed</a> <a href="{REPO}/issues/new">Suggest a fix</a></p></section></div></article>
{self.jar(s['tip']['recipe_heading'], s['tip']['line'])}
<section class="alt more"><div class="wrap"><h2>More {e(r['course'].lower())}</h2><ul class="recipes">{''.join(self.card(x, '../') for x in more)}</ul><p class="all"><a href="../#recipes">See all {len(self.recipes)} recipes</a> <a href="{PDF}">Download the cookbook (PDF)</a></p></div></section>"""
        thing = {"@type": "Recipe", "@id": url + "#recipe", "name": r["name"], "url": url, "description": self.describe(r), "recipeCategory": r["course"], "inLanguage": "en-US", "isPartOf": {"@id": SITE + "#book"},
                 "recipeIngredient": [plain(x) for x in r["items"]], "recipeInstructions": [{"@type": "HowToStep", "position": j, "text": plain(x)} for j, x in enumerate(r["steps"], 1)]}
        if r["yield"]:
            thing["recipeYield"] = r["yield"]
        graph = [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": r["name"], "isPartOf": {"@id": SITE + "#site"}, "about": {"@id": url + "#recipe"}}, thing,
                 {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Recipes", "item": SITE}, {"@type": "ListItem", "position": 2, "name": r["course"], "item": f"{SITE}#{slugify(r['course'])}"}, {"@type": "ListItem", "position": 3, "name": r["name"], "item": url}]}]
        title = f"{r['name']} Recipe"
        return self.page(path=r["slug"] + "/", title=title if len(title) > 44 else title + " | Family Cookbook", description=self.describe(r), body=body, graph=graph, script=COOK_JS, up="../")

    def recipe_md(self, r):
        out = [f"# {r['name']}", ""] + ([plain(r["note"]), ""] if r["note"] else []) + ([r["yield"] + ".", ""] if r["yield"] else []) + ["## Ingredients", ""]
        for head, items in r["groups"]:
            out += ([f"### {head}", ""] if head else []) + [f"- {x}" for x in items] + [""]
        return "\n".join(out + ["## Instructions", ""] + [f"{j}. {x}" for j, x in enumerate(r["steps"], 1)] + ["", f"From [Recipes]({SITE}), a family cookbook."]) + "\n"

    def home_md(self):
        s = self.site
        out = [f"# {s['h1']}", "", s["intro"].format(n=len(self.recipes)), "", f"- [Download the PDF]({PDF})", f"- [Source]({REPO})", "- [Tip jar](https://ko-fi.com/pid1)", ""]
        for c in self.courses:
            out += [f"## {c}", ""] + [f"- [{r['name']}]({SITE}{r['slug']}/index.md): {self.count(r)}" for r in self.recipes if r["course"] == c] + [""]
        return "\n".join(out + ["## Questions people ask", ""] + [x for q in s["faq"] for x in (f"### {q['q']}", "", q["a"], "")])


FIND_JS = """<script>{
const form=document.querySelector('.find'),q=document.querySelector('#q'),found=document.querySelector('.found'),courses=[...document.querySelectorAll('.course')],total=document.querySelectorAll('.course li').length;
form.hidden=false;
const text=new Map([...document.querySelectorAll('.course li')].map(li=>[li,' '+li.dataset.find.replace(/[^\\p{L}\\p{N}]+/gu,' ')+' ']));
// A whole word wins (gin isn't ginger); while someone is still typing, the start of a word will do.
const all=[...text.values()],forms=w=>[w,w+'s',w+'es'].map(x=>' '+x+' '),finder=w=>{const f=forms(w);return all.some(t=>f.some(x=>t.includes(x)))?t=>f.some(x=>t.includes(x)):t=>t.includes(' '+w)};
const run=()=>{const words=q.value.toLowerCase().split(/\\s+/).filter(Boolean).map(w=>w.length>3?w.replace(/e?s$/,''):w),tests=words.map(finder);let n=0;
for(const c of courses){let k=0;for(const li of c.querySelectorAll('li')){const hit=tests.every(t=>t(text.get(li)));li.hidden=!hit;k+=hit}c.hidden=!k;n+=k}
found.textContent=words.length?(n?`${n} of ${total} recipes match \\u201c${q.value.trim()}\\u201d`:`Nothing matches \\u201c${q.value.trim()}\\u201d. Try one ingredient.`):''};
q.addEventListener('input',run);
form.addEventListener('submit',ev=>{ev.preventDefault();run();document.querySelector('#recipes').scrollIntoView()});run();
}</script>
"""
COOK_JS = """<script>{
const tools=document.querySelector('.tools'),awake=document.querySelector('#awake');let lock=null,on=false;
tools.hidden=false;document.querySelector('#print').onclick=()=>print();
if('wakeLock' in navigator){awake.hidden=false;
const hold=async()=>{try{lock=await navigator.wakeLock.request('screen')}catch{on=false}show()};
const show=()=>{awake.setAttribute('aria-pressed',on);awake.querySelector('span').textContent=on?'Screen stays on':'Keep screen on'};
awake.onclick=async()=>{on=!on;if(on)await hold();else{await lock?.release();lock=null;show()}};
document.addEventListener('visibilitychange',()=>{if(on&&document.visibilityState==='visible')hold()})}
}</script>
"""


def read_source(folder, fetch):
    local = (folder / "recipes.md").read_text(encoding="utf-8")
    if not fetch:
        return local
    try:
        with urllib.request.urlopen(urllib.request.Request(RAW, headers={"User-Agent": "cookbook-build"}), timeout=15) as r:
            latest = r.read().decode("utf-8")
        parse(latest)
        return latest
    except (OSError, SystemExit, UnicodeDecodeError) as err:
        print(f"cookbook: using the copy in this repo ({err})", file=sys.stderr)
        return local


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    folder, out = pathlib.Path(args[0]), pathlib.Path(args[1])
    source = read_source(folder, "--fetch" in argv)
    book = Book(folder, source)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(folder / "assets", out / "assets")
    for name in ("share.png", "apple-touch-icon.png"):
        shutil.copyfile(folder / name, out / name)
    (out / "index.html").write_text(book.home(), encoding="utf-8")
    (out / "index.md").write_text(book.home_md(), encoding="utf-8")
    for i, r in enumerate(book.recipes):
        d = out / r["slug"]
        d.mkdir()
        (d / "index.html").write_text(book.recipe(i), encoding="utf-8")
        (d / "index.md").write_text(book.recipe_md(r), encoding="utf-8")
    (out / "llms.txt").write_text(f"# Recipes\n\n> {book.site['definition']}\n\n" + "\n".join(
        f"## {c}\n\n" + "\n".join(f"- [{r['name']}]({SITE}{r['slug']}/index.md)" for r in book.recipes if r["course"] == c) + "\n" for c in book.courses)
        + f"\n## The book\n\n- [PDF]({PDF})\n- [Source]({REPO})\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{p}</loc></url>\n" for p in ["", *[r["slug"] + "/" for r in book.recipes]]) + "</urlset>\n", encoding="utf-8")
    (out / "source-id.txt").write_text(hashlib.sha256(source.encode()).hexdigest() + "\n", encoding="utf-8")
    print(f"cookbook: {len(book.recipes)} recipes in {len(book.courses)} courses")


if __name__ == "__main__":
    main(sys.argv[1:])
