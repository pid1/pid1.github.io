---
title: "tattoo: AI RSS and YouTube Digest You Host Yourself"
url: https://tattoo.pid1.space/
description: "Open source nightly digest. tattoo reads the full articles and YouTube transcripts behind your feeds, keeps what matters to you and cites every point."
---

# Your feeds, read for you every evening

Pick the sites and YouTube channels you care about. Each evening tattoo reads the full article or transcript behind every new item, keeps only what matches your interests, and writes a briefing with each point linked to where it came from.

- Open source
- Runs at home
- Still being tuned

Every planned feature is built, and the filter is still being tuned. It starts in a mode that shows what it would have left out.

## The few things worth knowing

- **Every point has a source**: Each finding links to the paragraph or the moment in the video it came from, so you can check it or keep reading.

## What it reads

- **Reads the whole thing**: tattoo fetches the full article or transcript. It doesn't judge by the headline.
- **YouTube, by transcript**: Follow channels like any other feed. Points link to the timestamp.
- **Paste anything to add it**: Give it a site, a feed or a channel link and it works out the rest, then asks you to confirm.

## What it keeps

- **One briefing a night**: What matters from all your feeds, on one page, with the main point of each item first and the details under it.
- **Your interests, per source**: Write what you care about for each feed in plain words.
- **Silent on slow days**: If nothing is worth your time, your phone hears nothing.
- **See what it left out**: It starts by showing everything, with a reason for each item it would have dropped, so you can tune it first.

## Running it

- **Change your mind cheaply**: Content is kept, so a new set of criteria can be run again without fetching anything.

## And the details

- **A page for every day**: Each briefing is a plain file you can keep.
- **Prompts you can roll back**: Every prompt change is saved, and you can return to an earlier one.
- **Take your list with you**: Export and import your sources as a text file.

## Each evening

1. **Collect**: tattoo checks your feeds and fetches the full text behind each new item.
2. **Filter**: Claude scores each one against what you said you care about.
3. **Extract**: What passes is cut down to its main point and cited findings.
4. **Deliver**: The page is written, and a digest goes to your phone if there's something in it.

## Good to know first

- **Private network only**: There's no sign-in and no HTTPS. Don't expose it to the internet.
- **The filter is still learning**: Leave it in the mode that shows rejected items until you agree with its choices.
- **Some pages can't be read**: Paywalls and missing transcripts fall back to the summary, or are marked unavailable.

## Run it at home

One container and two folders. Add your sources and keys on the settings page.

What you need:

- Docker, on a home server or a NAS
- A private network such as Tailscale: tattoo has no sign-in
- An Anthropic API key
- Optional: a YouTube API key, and Pushover for phone alerts

What it costs: The software is free. Reading and summarizing use an Anthropic API key, billed by how much your feeds publish. A cap on items per source keeps it in check.

Docker:

```
docker run -d --name tattoo --restart unless-stopped \
  -p 6868:8000 \
  -v ./data:/data \
  -v ./dist:/dist \
  --env-file .env \
  ghcr.io/pid1/tattoo:latest
```

Then open:

```
http://localhost:6868/settings
```

Put your Anthropic key in .env, or on the settings page. [Read the docs](https://github.com/pid1/tattoo#readme).

## Questions people ask

### How is this different from an RSS reader?

A reader shows you everything. tattoo reads everything and shows you the part that matches what you told it you care about.

### Can I trust the summaries?

Check them: every finding links to the paragraph or timestamp it came from. It's still a language model, so follow the link for anything that matters.

### Does it work with YouTube?

Yes. Add a channel and tattoo reads the transcript of each new video. A video with no transcript is marked as unavailable.

### What does it cost to run?

It depends on how much your sources publish. Each new item is read by Claude through your own API key, with a daily cap per source.

### Can I put it on the internet?

Not as it is. It has no sign-in, so keep it on a private network such as Tailscale.

### What does the name mean?

Tattoo is the evening bugle call, the end-of-day counterpart to reveille.

## Links

- [Source](https://github.com/pid1/tattoo)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
