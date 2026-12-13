---
title: "rx: Turn a uConsole into an Off-Grid Ham Radio Station"
url: https://rx.pid1.space/
description: "One open source script sets up a ClockworkPi uConsole with SDR, JS8 and WSPR decoding, Meshtastic or MeshCore, offline maps and GPS time. Works with no network."
---

# A field station that fits in one hand

Comms for when the infrastructure isn't there. One script turns a ClockworkPi uConsole into a field receiver with JS8 and WSPR decoding, a LoRa mesh node with offline maps, and a clock that stays right without a network.

- Open source
- Works off-grid
- Safe to run again

## Ready before you need it

- **A mesh node in the same case**: Run Meshtastic or MeshCore on the built-in LoRa radio, with messaging, node lists and map tiles stored on the card.
- **One script, start to finish**: It sets up the radio, the mesh, the clock, the desktop and the firewall. Run it again any time: a run that changes nothing writes nothing.

## On the air

- **Switch radios with one word**: `radio NAME` closes what's running and brings the next setup up, tuned and playing, where you left it.
- **JS8 and WSPR decoded**: rxd, installed at a pinned release, decodes both and maps the stations it hears offline.
- **Find a transmitter on foot**: Put the uConsole in your pack and watch your phone. rxd uses the SDR and GPS to narrow down where a fixed transmitter is. Tested in simulation so far.

## The device

- **Time without a network**: GPS pulses, a battery-backed clock and chrony keep time good enough for JS8 with no internet.
- **A desktop for a 5-inch screen**: i3 with Alt as the modifier, Atkinson Hyperlegible type, and a screen that stays on.
- **Power rails on demand**: Switch the GPS, LoRa, SDR and USB on or off from one command.

## Built to be trusted

- **One command to stay current**: `sudo maint` upgrades packages and reapplies the setup, with the kernel held so an update can't take the display away.
- **Closed by default**: Inbound traffic is denied except SSH with keys, and the tuning page from your own network.
- **Quiet until asked**: No mesh runs at boot, and neither mesh ever sends your position.

## And the details

- **See it before it runs**: Add `--dry-run` to see what would change, or `--only` to run one part.
- **Tab completion**: Profile names and mesh contacts complete as you type.
- **CHIRP included**: Program your handhelds from the same device.

## From a blank card to listening

1. **Flash the card**: Write Rex's image to a microSD card and finish its first-boot wizard.
2. **Run the script**: One line sets up everything, then reboot.
3. **Listen**: `radio ghostnet` tunes 7.107 MHz and starts decoding. `radio noaa` switches to weather.
4. **Go off-grid**: The clock and the maps keep working with no network.
5. **Keep it current**: Run `sudo maint` when you're back online.

## Good to know first

- **One hardware target**: It's written for the CM4 uConsole with the AIO v2 board.
- **Some settings are local**: Mesh channels and a few station presets are for North Texas. Change them for your area.
- **One switch is yours**: Below 30 MHz the Ham It Up needs its physical switch flipped. `radio` tells you when.

## Set up a uConsole

Start from a fresh card, after Rex's first-boot wizard has made your account.

What you need:

- A ClockworkPi uConsole with a CM4 Lite
- The HackerGadgets AIO v2 board: SDR, LoRa, GPS and clock
- Rex's Debian Bookworm image on a microSD card
- An upconverter such as the Ham It Up, for HF

What it costs: Nothing for the software. The hardware is a uConsole with a CM4 and an AIO v2 board.

See what it would do:

```
curl -fsSL pid1.space/rx | sudo bash -s -- --user NAME --dry-run
```

Set it up:

```
curl -fsSL pid1.space/rx | sudo bash -s -- --user NAME
sudo reboot
```

Listen:

```
radio
radio ghostnet
```

Replace NAME with the account you made. [Installation guide](https://github.com/pid1/rx/blob/main/docs/install.md).

## Questions people ask

### Which hardware does it support?

A ClockworkPi uConsole with a CM4 Lite, the HackerGadgets AIO v2 board and Rex's Debian Bookworm image. Other boards aren't tested.

### Can it transmit?

The SDR side is receive only. The LoRa mesh does transmit, when you start it, on the unlicensed band.

### Can it find a transmitter?

Yes, one that stays put. With the uConsole in your pack, open rxd's Find page on a phone that shares a network with it, such as the phone's own hotspot, then walk or drive. The likely area starts wide and narrows as you cover ground. So far this has been tested in simulation only.

### Is it safe to pipe a script to sudo?

Read it first: it's one file on GitHub. Run it with --dry-run to see what would change. A truncated download stops before it runs half a script.

### Does it work without internet?

Yes, after setup. Time comes from GPS and the onboard clock, map tiles are on the card, and nothing needs the network after provisioning.

### What settings does the mesh use?

The North Texas community's, for both Meshtastic and MeshCore. If you live elsewhere, change the region's channel settings to match your local mesh.

### What does it cost?

The script is free and open source. You buy the uConsole, the AIO v2 board and, for HF, an upconverter.

## Links

- [Source](https://github.com/pid1/rx)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
