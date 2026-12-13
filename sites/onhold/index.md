---
title: "onhold: An AI Agent That Makes Phone Calls for You"
url: https://onhold.pid1.space/
description: "Open source AI phone agent for Claude. It calls the office, waits on hold, asks your questions and reports back. You approve every call. Runs on Cloudflare."
---

# It sits on hold so you don't have to

Tell Claude what you need to find out. An AI voice agent makes the call, says up front that it's an AI calling for you, waits on hold, asks your questions and writes down the answers. Nothing dials until you approve the exact call.

- Open source
- You approve every call
- US and Canada numbers

## You decide. It dials. You get the answers.

- **It only knows what you tell it**: The agent gets your name, a callback number and what that one brief says. It has no access to your calendar, contacts or email.
- **A report when it hangs up**: Each question with its answer, what's left for you to do, and any reference number. It waits for Claude and goes to your phone.

## On the call

- **Always says it's an AI**: It introduces itself as an AI assistant calling on your behalf, and never claims to be you.
- **Works the phone menu**: It listens to recordings, presses the right keys and remembers the path for next time.
- **Waits on hold**: Up to an hour a call, so you can do something else.

## What it won't do

- **You approve the exact call**: Claude shows you the opening line, the voicemail it would leave and every fact the agent will know. Say no and nothing happens.
- **Never shares the dangerous things**: A brief with a Social Security, card or bank account number is refused before anything dials.
- **Doesn't commit you**: It won't book, cancel or agree to anything new for you. If they need you, the report says so.
- **Calls at decent hours**: Only between 8 AM and 8 PM where the business is.

## Afterward

- **No recordings**: Audio isn't recorded. Transcripts are deleted after 30 days.
- **Every call is graded**: Six safety checks run on each call, and a failed one is flagged.

## And the details

- **One owner**: Only you can draft or place calls, behind Cloudflare Access.
- **A pause switch**: One setting refuses every call.
- **Account numbers, when needed**: Approve a number for one call and it can be keyed into that business's menu.

## One call, start to finish

1. **Ask**: Tell Claude who to call and what you need to know.
2. **Check**: Read the preview: the opening line, the questions and what may be shared.
3. **Approve**: Say yes and it dials right away. A draft expires after 30 minutes.
4. **Carry on**: It handles the menu, the hold and the questions.
5. **Read the report**: The answers are waiting, with anything left for you to do.

## Good to know first

- **Some offices will hang up**: Not everyone will talk to an AI. The report says what happened, and you can call yourself.
- **Calls happen now**: There's no scheduling. Ask when you want the call made, in the business's calling hours.
- **Transcripts reach its providers**: ElevenLabs and Twilio carry the call. Share only what the call needs.

## Set it up

It takes about an hour, once. You'll connect ElevenLabs, Twilio, Cloudflare and Claude.

What you need:

- An ElevenLabs account and a Twilio number
- A Cloudflare account, on the free plan
- Claude, with custom connectors
- About an hour for setup

What it costs: About $0.50 for a typical five-minute call, paid to ElevenLabs and Twilio, plus about $1.15 a month for a phone number. Cloudflare is free at this scale. A call that holds for the full hour can reach about $5.60.

Get the code:

```
git clone https://github.com/pid1/onhold && cd onhold
uv sync
npm ci
```

In Claude, add a custom connector:

```
https://YOUR-HOST/mcp
```

The guide goes through each account, step by step. [Setup guide](https://github.com/pid1/onhold/blob/main/docs/deploy.md).

## Questions people ask

### Does it pretend to be me?

No. It says it's an AI assistant calling on your behalf, to the first person it reaches, and never claims to be you.

### What does a call cost?

A typical five-minute call is about $0.40 to ElevenLabs, $0.07 to Twilio and a few cents for the language model. A call is capped at one hour, about $5.60.

### Can it book appointments?

It asks and reports. It won't book, cancel or agree to anything on its own. If the office needs a decision, the report tells you.

### Who can it call?

Regular numbers in the US and Canada, between 8 AM and 8 PM where the business is. Premium-rate and service numbers are refused.

### Are calls recorded?

No audio is kept. The transcript is stored for 30 days, then deleted. The opening line tells the other person the call is transcribed.

### Can I use it for sales calls?

No. It's built for one person's own errands: each call needs its own approval, and there's no list, schedule or redial.

### Do I need Claude?

Yes, or another client that supports MCP servers with sign-in. Claude is what it's made for.

## Links

- [Source](https://github.com/pid1/onhold)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
