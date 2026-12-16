# Project sites

Each folder is one landing page, `<name>.pid1.space`, built from two files:

- `features.json`: what the project does. A copy of `marketing/features.json` in its own repo.
- `site.json`: what the page promotes, the search copy and the FAQ.

`sites/` is generated from here and committed. Never edit it by hand. The generator is the
`cygnus-project-sites` skill in the private `cygnus-dev` Claude plugin (`K` is that skill's folder):

```bash
python3 $K/scripts/project_sites.py check projects
python3 $K/scripts/project_sites.py build projects sites
PLAYWRIGHT_FROM=<package.json> node $K/scripts/share_cards.mjs sites
node --test worker.test.mjs
```

`worker.js` serves the sites and says which hostnames also run an app. A new site needs its name in
`PROJECTS` there and a route in `wrangler.toml`.
