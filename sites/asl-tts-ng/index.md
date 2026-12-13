---
title: "asl-tts-ng: ElevenLabs Text to Speech for AllStarLink"
url: https://asl-tts-ng.pid1.space/
description: "Drop-in replacement for ASL3's asl-tts. Natural ElevenLabs voices for SkywarnPlus-NG alerts and announcements, with automatic fallback to Piper. Open source."
---

# Give your node a voice people want to hear

Give your node a voice people want to hear. asl-tts-ng is a drop-in for ASL3's `asl-tts` that speaks weather alerts and announcements with ElevenLabs, and hands over to the stock Piper voice the moment anything goes wrong.

- Open source
- One Python file
- Falls back to Piper

## A better voice that can't let you down

- **A drop-in, down to the file**: Same arguments and the same 8 kHz μ-law file as `asl-tts`. Point SkywarnPlus-NG at it by changing one setting.
- **The hourly time, in the same voice**: Re-record about 160 word clips once, and the time and weather match your alerts. The stock recordings are never touched.

## The voice

- **A tornado warning never goes out silent**: No key, no network, no credits, a timeout or a bug: whatever fails, the stock Piper voice speaks instead, and the log says why.
- **Remembers what it has said**: A phrase it has spoken before plays from disk and costs nothing.
- **A hard deadline**: ElevenLabs gets 15 seconds by default, connection and download included. Then Piper takes over.

## On your node

- **No transcoding**: It asks ElevenLabs for telephone-quality audio directly, so there's no ffmpeg or sox to install.
- **One file, nothing to install**: A single Python program that uses only the standard library, tested on the Python that ASL3 nodes run.

## And the details

- **Choose a voice**: List the voices on your account and set the one you like, with control over speed and steadiness.
- **Check your settings**: `asl-tts-ng check-config` prints what's in effect and confirms the fallback works.
- **Time on demand**: Add a DTMF command that plays the time and weather whenever someone asks.

## What happens on every announcement

1. **Something calls it**: SkywarnPlus-NG, a cron job or you, with the usual arguments.
2. **It checks the cache**: A phrase it knows plays right away.
3. **It asks ElevenLabs**: New text is spoken in your chosen voice, within the deadline.
4. **Or Piper steps in**: If anything fails, the stock voice says it, and the log notes the reason.

## Good to know first

- **Your text goes to ElevenLabs**: Anything you ask it to speak is sent to their service. Piper runs on the node.
- **Credits run out**: When they do, announcements carry on in the Piper voice until they renew.
- **The sound pack is a little quieter**: Its clips come out about 3 to 4 dB below the stock recordings.

## Install it on your node

Run these on the node itself. The last line plays on the air, so use your own node number.

What you need:

- An AllStarLink 3 node
- An ElevenLabs API key

What it costs: The software is free. ElevenLabs bills in credits: a 1,500-character weather description is about 750 credits with the default model. Repeated phrases come from the cache and cost nothing.

Install:

```
git clone https://github.com/pid1/asl-tts-ng && cd asl-tts-ng
sudo ./install.sh
sudoedit /etc/asl-tts-ng.conf      # paste your api_key
```

Test:

```
asl-tts-ng check-config
sudo -u asterisk asl-tts-ng -n 123456 -t "This is a test."
```

Then point SkywarnPlus-NG at it. [Installation guide](https://github.com/pid1/asl-tts-ng/blob/main/docs/installation.md).

## Questions people ask

### What happens if my internet goes down?

asl-tts-ng runs the stock asl-tts with the same arguments, so Piper speaks the announcement. Phrases it has already cached still play in the ElevenLabs voice.

### How much does ElevenLabs cost?

It depends on your plan. With the default model, a 1,500-character weather description uses about 750 credits, and the one-time sound pack about 600. Repeated alert titles come from the cache for free.

### Does it work with SkywarnPlus-NG?

Yes, it was built for it. Set audio.tts.asl_tts_binary to the asl-tts-ng path and restart the service.

### Does it work on ASL2 or HamVoIP?

It's written for AllStarLink 3, where asl-tts and Piper are already installed. Other systems aren't tested.

### Can I go back?

Yes. Set the binary back to asl-tts and restart. Nothing in ASL3 is modified.

### Is my API key safe in the logs?

Yes. Each fallback is logged with its reason and never with the key.

## Links

- [Source](https://github.com/pid1/asl-tts-ng)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
- asl-tts-ng is an independent project. It is not part of, or endorsed by, AllStarLink, Inc.
