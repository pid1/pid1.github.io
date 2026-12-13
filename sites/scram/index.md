---
title: "scram: A Hard Spending Limit for Cloudflare Workers"
url: https://scram.pid1.space/
description: "Cloudflare budget alerts don't cap your bill. scram does: it prices usage every 15 minutes and takes your Workers offline at the limit you set. Open source."
---

# The spending limit Cloudflare doesn't have

Cloudflare's budget alerts tell you about a bill. They don't stop it. scram prices your account's usage every 15 minutes and, past a line you set, cuts every Worker off the internet. It never touches code or data, and one call puts it all back.

- Open source
- Checks every 15 minutes
- Reversible

## An alert tells you. This stops it.

- **Know what you've spent today**: scram reads your usage and prices it against Cloudflare's published rates every 15 minutes, meter by meter. Budget alerts are worked out once a day.
- **Ask what it would do**: List everything a trip would switch off, at any time, before you trust it with the switch.

## Watching

- **Covers new projects by itself**: It finds every Worker, route and schedule on each run. There's no list to maintain.
- **Says when it can't see**: If a source fails, the total is marked as an undercount. It never reads a blank as zero.

## When it trips

- **Pulls the plug at your number**: Cross your limit and it removes routes, custom domains, cron schedules and workers.dev addresses, so nothing can run up the bill.
- **One call puts it back**: What it removed is written down first. Restore brings back every route, domain and schedule.
- **Never deletes your work**: No Worker, code, binding, stored object or database row is ever deleted.

## Built to be safe

- **Arrives disarmed**: It watches and reports for as long as you like, and marks trips as dry runs until you arm it.
- **Protect what must stay up**: Name the Workers it must never touch, or choose which kinds of things it may switch off.

## And the details

- **A warning first**: Get a notification at a lower amount, before anything happens.
- **Six products priced**: Workers, D1, R2, Durable Objects, Vectorize and Queues.
- **A manual trip**: Pull the switch yourself when something is clearly wrong.

## From install to armed

1. **Deploy it**: The setup script creates the database and the secrets.
2. **Watch**: It prices your usage and records what it would have done.
3. **Compare**: Check its number against Billable Usage in the Cloudflare dashboard.
4. **Arm it**: Set one secret. Clear it any time to disarm.

## What it can't promise

- **Faster than 15 minutes gets through**: A spike can spend for up to a check interval, plus the time Cloudflare takes to report usage.
- **It runs on what it polices**: If Cloudflare's API or analytics are down, scram can't act. A failed check notifies you.
- **Storage keeps costing**: Stored data still accrues charges after a trip. scram won't delete it for you.
- **Plan fees aren't covered**: It limits usage charges. Subscriptions such as the $5 Workers plan continue.

## Install it

It runs as a Worker in your own account, so your usage and your token stay there.

What you need:

- A Cloudflare account, on the Workers Paid plan for this to matter
- Node 22 or later, for setup
- An API token that can read analytics and edit Workers and routes

What it costs: Nothing. It makes about 2,880 Worker requests a month, well inside the free tier.

Deploy:

```
git clone https://github.com/pid1/scram && cd scram
npm install
npx wrangler login
./scripts/setup.sh
npm run deploy
```

Arm it, when you're ready:

```
printf 1 | npx wrangler secret put ARMED
```

Save the admin token the script prints. It can't be shown again. [Setup guide](https://github.com/pid1/scram#setup).

## Questions people ask

### Doesn't Cloudflare have budget alerts?

It does, and they only notify you. Cloudflare says they don't cap usage, and they're computed once a day from the day before.

### Will it delete my Workers?

No. It removes the ways traffic and schedules reach them. The code, bindings and stored data are untouched, and restore puts the routes back.

### What does a visitor see after a trip?

Your Workers stop answering on their routes and domains until you restore them. That's the trade: an outage in place of a bill.

### How accurate is the estimate?

It follows Cloudflare's published prices, and the tests check it against Cloudflare's own billing examples. It's still an estimate, so compare it with your dashboard for a few days before arming it.

### Can it go wrong and shut me down?

It ships disarmed. Watch what it would have done first, and name any Workers it must never touch.

### Should I use the free plan instead?

If your traffic fits, yes. The Workers Free plan has no usage billing at all, which is a stronger guarantee than any tool.

## Links

- [Source](https://github.com/pid1/scram)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
- scram is an independent project, not affiliated with Cloudflare.
