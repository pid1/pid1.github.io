---
title: "reveille: A Plain Text Morning Briefing for Emergencies"
url: https://reveille.pid1.space/
description: "An open source daily briefing in under 20 KB: weather alerts, grid status, local incidents and HF bands, with an AI summary. No JavaScript. Loads on 2G."
---

# A morning briefing for when the network is on fire

One plain page, rebuilt before dawn: weather alerts, the forecast, grid status, local incidents and HF band conditions, with a short summary on top. It's under 20 KB with no JavaScript, so it opens on the worst connection you have.

- Open source
- Under 20 KB
- No JavaScript

Built for one town in Texas. The sources are easy to read in the code, and you'd swap in your own for anywhere else.

## Everything you need, nothing to load

- **The bottom line, first**: A short summary says what changed and what to act on. On a quiet day it says NSTR, nothing significant to report, and leaves you alone.

## On the page

- **Alerts and forecast**: National Weather Service alerts, three days of forecast, and the severe storm outlook when there's a risk.
- **Grid status**: Conditions on the Texas power grid, shown only when they aren't normal.
- **Incidents nearby**: Reports within 25 miles in the last 24 hours, from a community-run map.
- **HF band conditions**: Day and night conditions for each band group, for radio operators.
- **Local feeds, read for you**: City, police and fire posts feed the summary, with a link when there's something new.

## Getting it to you

- **Small enough for a bad day**: No scripts, fonts, images or trackers. A page this size loads on a 2G fallback, hotel Wi-Fi or a tethered phone in a storm.
- **Wakes your phone only when it matters**: The summary is sent as a notification when there's something to say. Quiet mornings stay quiet.
- **Says what failed**: A source that's down is named in one line at the top, so a quiet page never hides a broken one.

## And the details

- **Last good copy**: Slow-moving data falls back to yesterday's copy, clearly labeled.
- **Two ways to build**: Cloudflare builds the page, and GitHub Actions steps in if it doesn't.
- **A fuller page**: A second page adds hourly weather and seven days, rebuilt every ten minutes.

## Before you wake up

1. **Before dawn**: A scheduled build starts at about 4:20 AM.
2. **It gathers**: Each source is fetched on its own, so one failure doesn't stop the rest.
3. **It sums up**: Claude writes a few sentences, or NSTR.
4. **You read**: The page is live, and your phone buzzes if there's news.

## Good to know first

- **Once a day**: Conditions change after the build. Check a live source before you act.
- **Tuned for one place**: Expect to replace several sources for your own area.
- **Other people's data**: Community maps and public APIs go down or change. The page tells you when they do.

## Run your own

Try it on your computer first. Deploying it needs a Cloudflare account and a schedule.

What you need:

- A Cloudflare account and a fork of the repo
- Your location, and local feeds to replace the Texas ones
- Optional: API keys for the summary, grid status and phone alerts

What it costs: Hosting is free. The AI summary needs an Anthropic API key and makes one short call each morning. Without a key, the page builds with the raw data.

Build it locally:

```
git clone https://github.com/pid1/reveille && cd reveille
uv sync
# put your location in .env, see the README
uv run --env-file .env python build.py
open dist/index.html
```

The README covers deployment, the schedule and every optional key. [Setup guide](https://github.com/pid1/reveille#local-development).

## Questions people ask

### Can I use it for my town?

Yes, with some work. Weather follows your coordinates. The city feeds, the county and the Texas grid source are fixed in the code, so you'd fork it and replace those.

### Is it an emergency alert system?

No. It's rebuilt each morning. Sign up for your local alert system for anything urgent.

### Why no styling?

Every byte costs something on a bad connection. Plain text also still works years from now.

### Does it need AI?

No. The summary is optional. If the AI service is down or you skip the key, the page shows the data without it.

### What does NSTR mean?

Nothing significant to report. It tells you the data was checked and nothing needs your attention.

### What does the name mean?

Reveille is the bugle call that starts the day. Its evening counterpart is tattoo.

## Links

- [Source](https://github.com/pid1/reveille)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
