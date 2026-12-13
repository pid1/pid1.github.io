---
title: "rxd: Headless RTL-SDR Receiver with JS8 and WSPR Decoding"
url: https://rxd.pid1.space/
description: "Open source RTL-SDR receiver for Raspberry Pi. Decodes JS8 and WSPR, maps stations offline, streams audio to your phone and helps you find a transmitter."
---

# A receive station that runs itself

Plug an RTL-SDR into a small Linux computer. rxd tunes it, decodes JS8 and WSPR all day, maps every station it hears on offline tiles, plays the audio on your phone, and helps you find where a signal comes from. It is receive only.

- Open source
- Runs on a Raspberry Pi
- Receive only

## What it hears, and where

- **Its own JS8 decoder**: Heartbeats, CQs and messages in all four speeds, decoded by rxd itself. On the same 17 minutes of 40 meters it decoded 92% of the messages JS8Call did.
- **Find the transmitter**: Tune to a signal, press Start, then walk or drive. rxd maps where a fixed transmitter probably is, and the area narrows as you cover more ground.
- **It picks the band**: On Auto, rxd weighs band conditions, the sun at your grid and what it has heard at this hour, then moves when another band is clearly better.
- **Listen on your phone**: Open the web page on any device on your network and the audio plays there. Weather radio, GMRS and CB channels are built in.

## Decoding

- **Every station on a map**: Stations you hear on JS8 and WSPR appear with great-circle paths, on tiles stored on disk. No internet needed.
- **WSPR spots, reported**: Decodes WSPR with wsprd and reports the spots to WSPRnet under your call and grid. Unsent spots wait until you're back online.

## Listening

- **Sets its own gain**: rxd adjusts the RF gain from the raw signal, and cleans up the audio you hear. The decoders always get it untouched.
- **HD Radio on FM**: With nrsc5 installed, FM broadcast stations switch to HD once it's clean, with the station name and what's playing.

## Finding a signal

- **Maps for places with no signal**: Download street, terrain and satellite maps of an area before you leave. Terrain and satellite cover the US only.
- **Nothing to aim or press**: Readings are automatic, about ten a second, with the GPS position of each. Leave the receiver in a backpack and watch your phone.

## Running it

- **An HTTP API first**: The web page and the terminal client both use the same documented, versioned API. Build your own client on it.
- **Light on a Pi**: Live on 40 meters, an earlier build used 17% of one CM4 core for the receiver and 25% for its JS8 decoder.
- **A terminal client**: rxd-tui has the Digital, Listen and Manual views, and can play the audio on its own machine.

## And the details

- **Take the search with you**: Save a search as GPX or GeoJSON.
- **One command to switch**: `radio NAME` brings a profile up, tuned and ready, where you left it.
- **Grid from a GPS**: Takes your grid through gpsd and keeps only six characters, never the precise position.
- **Warns about the clock**: JS8 and WSPR fail silently when the time is off by about two seconds, so rxd shows what chrony says.

## An afternoon with rxd

1. **Start it on WSPR**: Set the band plan to Auto. rxd checks conditions and picks a band.
2. **It decodes**: Every two minutes it records a slot, decodes it and reports the spots.
3. **It looks again**: Every half hour it scores the bands, and moves if another is clearly better.
4. **You tune in**: Open the page on your phone, choose a station and listen.

## Good to know first

- **One channel at a time**: One dongle hears one slice of spectrum. Auto moves it between bands.
- **No password on the page**: Anyone who can reach it can tune the radio, so keep it on your own network.
- **The clock must be right**: JS8 and WSPR need time within about two seconds. Use chrony or a GPS.
- **Finding a transmitter takes ground**: The likely area starts out very wide and narrows after a mile or more of walking. So far it has been tested in simulation only, so treat it as a guide.

## Install rxd

On Raspberry Pi OS or Debian. Releases come with a checksum, and the installer is safe to run again.

What you need:

- An RTL-SDR receiver. HF needs an upconverter, or a dongle that tunes HF
- A Raspberry Pi CM4 or similar, on Linux with systemd and PipeWire or PulseAudio
- Python 3.11 or later, with numpy and scipy
- A GPS receiver, read through gpsd, to search for a transmitter

What it costs: Nothing for the software. You supply the RTL-SDR, the computer and an antenna.

Packages:

```
sudo apt install python3-numpy python3-scipy \
  librtlsdr0 libpulse0 wsjtx chrony
```

A release, checked:

```
v=0.7.0
curl -fLO https://github.com/pid1/rxd/releases/download/v$v/rxd-$v.tar.gz
curl -fLO https://github.com/pid1/rxd/releases/download/v$v/rxd-$v.tar.gz.sha256
sha256sum -c rxd-$v.tar.gz.sha256 && tar xzf rxd-$v.tar.gz
sudo python3 rxd-$v/install.py --prefix /usr/local --user "$USER"
```

Then write your station file and run `radio js8`. [Installation guide](https://github.com/pid1/rxd/blob/main/docs/install.md).

## Questions people ask

### What hardware do I need?

An RTL-SDR dongle, an antenna and a small Linux computer. It was written on a ClockworkPi uConsole with a Raspberry Pi CM4. For HF you also need an upconverter or a dongle that tunes HF.

### Can it transmit?

No. Nothing in rxd transmits. Reporting WSPR spots uses your callsign and grid.

### Do I need JS8Call installed?

No. rxd has its own JS8 decoder, written from the protocol. WSPR decoding uses wsprd, from WSJT-X.

### Does it work without internet?

Yes. The map, the callsign lookup and the decoders are all local. The band plan scans bands by itself, and unsent WSPR spots wait.

### Can it find where a signal is coming from?

Yes, for a transmitter that stays put. It needs a GPS. Start a search, then walk or drive, and rxd draws where the transmitter probably is from how the signal strength changes. It needs some distance: the area starts out very wide. It can't follow one that moves, and so far it has been tested in simulation only.

### Can I use it from my phone?

Yes. Open the web page rxd serves and press Listen on this device. Set it to accept your network first, and keep it behind a firewall because it has no password.

### Can it listen to more than one frequency at once?

No. It receives one channel from one RTL-SDR at a time.

## Links

- [Source](https://github.com/pid1/rxd)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
