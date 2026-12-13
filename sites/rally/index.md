---
title: "Rally: Self-Hosted Family Calendar and Command Center"
url: https://rally.pid1.space/
description: "Open source family command center: shared calendar, to-dos, shopping, meals and packing lists, with a morning briefing written by AI. Runs on your own server."
---

# One shared plan for the day, on every screen in the house

One calendar, one to-do list, one shopping list, tonight's dinner, the packing lists and the emergency kit. Every morning Rally turns all of it, plus the weather, into a short plain-language briefing for the whole house.

- Open source
- Runs at home
- Built for a household

## A day that runs itself a little more

- **One calendar for everyone**: Rally's own events sit beside Google, iCloud and any ICS feed, color-coded by person, with repeating events and one-off changes.
- **Packing lists that pack themselves**: Keep a list for swim, the beach or the school bag. Put it on a day and everyone sees what they're packing and which bag it goes in.
- **Ask Claude about your day**: Connect it once and anyone in the house can ask what's on today, add sunscreen to the beach list or plan next week's dinners.

## Plan the day

- **A briefing before breakfast**: At 4 AM Rally reads the calendars, the forecast, what's due and what's for dinner, and writes the family a short plan. The kitchen screen has it when you come down.
- **To-dos that reach one person**: Hand a task to someone and only their phone buzzes. Tasks can repeat daily, weekly or monthly.
- **Only the people involved hear**: Move the dentist and the people going get a notification. Nobody else does.
- **A note for the day**: Soccer bag by the door. It appears that morning between the weather and the schedule.

## Run the house

- **A shopping list by store**: Items fill in from what you've bought before and group by store, so one trip fits on one screen. Add to it with Siri.
- **Dinner plans**: Plan the week and remember how each meal went.
- **Emergency kit tracking**: Know what's in the kit, where it is and when it expires, with a list to print on the way out the door.

## Yours, and accountable

- **Stays in the house**: Rally runs on your own hardware. What leaves is what you send your AI provider, and what Claude asks for on your behalf.
- **It knows who did what**: There are no passwords on the kitchen screen, and every change is still recorded with who made it.
- **Phone to wall display**: Every page works on a phone, a laptop or a wall screen, and reads well on e-ink.

## And the details

- **Encrypted backups**: Scheduled backups are encrypted before they leave home.
- **Phone calls, if you add them**: Pair it with onhold and Claude can turn a to-do into a phone call.
- **Tonight's games**: The briefing can mention when your teams play.

## A day with Rally

1. **4 AM**: Rally reads the calendars, the forecast, the to-dos and the dinner plan, and writes the briefing.
2. **Breakfast**: The kitchen screen shows it, with the note someone left for today.
3. **During the day**: Tasks and changes reach only the people they involve.
4. **On the way home**: Ask Siri to add milk, or ask Claude what's left on the list.
5. **Evening**: Tomorrow's bags are listed, by who packs what.

## Good to know first

- **You're the administrator**: Rally runs on your hardware, so updates and backups are yours. Both are documented.
- **Keep it private**: There are no passwords, by design. It belongs on a home network or a private VPN.
- **Weather is US only**: Forecasts come from the National Weather Service.

## Start it at home

One container. Open the settings page and it walks you through the rest.

What you need:

- Docker, on a NAS, a home server or a spare computer
- An AI provider for the briefing: Anthropic, or any OpenAI-compatible endpoint, local ones included
- A National Weather Service forecast link for where you live (US)

What it costs: Rally is free. The morning briefing uses an AI provider you choose: pay for an API key, or run a local model for nothing.

Docker:

```
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/data:/data \
  --name rally \
  --restart unless-stopped \
  ghcr.io/pid1/rally:latest
```

Then open:

```
http://localhost:8000/settings
```

Connecting Claude takes about half an hour, once. [Installation guide](https://github.com/pid1/rally/blob/main/docs/installation.md).

## Questions people ask

### What do I need to run it?

A computer at home that can run Docker and stays on, such as a NAS. You also need an AI provider for the briefing, which can be a local model.

### Does it replace Google Calendar?

It can, but it doesn't have to. Rally shows Google, iCloud and ICS calendars beside its own events.

### Is my family's data sent anywhere?

Rally runs on your own hardware. The briefing sends the day's details to the AI provider you pick, and the optional Claude connection sends what Claude asks for. With a local model and no connector, it stays home.

### Why is there no login?

A shared kitchen screen shouldn't need a password. Run Rally on your home network or a private VPN, and don't put it on the open internet.

### Does it work outside the US?

The calendar, lists and Claude connection do. The weather comes from the US National Weather Service.

### Is there a phone app?

It's a web page built for phones first. Add it to your home screen. Notifications arrive through Pushover.

## Links

- [Source](https://github.com/pid1/rally)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
