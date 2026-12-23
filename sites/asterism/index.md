---
title: "Asterism: AllStarLink Node on an ESP32, No Raspberry Pi"
url: https://asterism.pid1.space/
description: "Open source Rust firmware that runs an AllStarLink node on an ESP32 board, with no Asterisk and no Linux. Flash release 0.1.1 or build it from source."
---

# Your AllStarLink node, minus the Raspberry Pi

Run an AllStarLink node with no Asterisk, no Linux and no Raspberry Pi. Asterism is open source Rust firmware for ESP32 boards that registers with AllStarLink, takes connections from apps and links to other nodes.

- Open source
- Runs on ESP32
- Written in Rust

Early development. Release 0.1.1 is experimental, and there's no radio interface yet.

## Small board, full node

- **A real node over Wi-Fi**: Registers with AllStarLink, and bridges up to eight connections from apps and other nodes.
- **Hear your mesh read aloud**: On the Heltec E290, pick one MeshCore or Meshtastic channel and hear its messages in a natural voice. It only listens on LoRa, and linked nodes never hear it.
- **Run it from your agent**: Ask your agent who's connected, link a node, drop a link or change a setting. It works from any computer that can reach the node and log in, and listens only unless you ask to talk.
- **A web page for settings**: Check status, link nodes, add accounts and change settings from a browser on your own network.

## As a node

- **Links with the usual commands**: Connect and disconnect with the DTMF commands you know, like `*3` and `*1`, accept links from other nodes, and keep one link that comes back by itself.
- **Works with apps**: Accepts IAX clients and AllStarLink app sign-ins, including Pocket Shack. Speaks u-law, ADPCM and GSM audio, so older gear can link too.
- **Shows if calls can get in**: The status page shows whether calls from the internet have reached the node. If your router allows it, the node can open its own port.
- **Shows on the stats pages**: Can report links and uptime to AllStarLink's stats service, as ASL3 does. Off unless you turn it on.

## On the board

- **Status you can read across the room**: On boards with e-ink, the screen shows your node number, registration and who's connected, with a QR code for the web page. It has no glow at night.
- **Boards from a MagTag to a night light**: Runs on the Heltec Vision Master E290, generic ESP32-S3 boards with 16 MB flash and 8 MB PSRAM, the Adafruit MagTag and the Nanit Light & Sound.
- **Ready to flash**: Release 0.1.1 has a ready-made image for generic ESP32-S3 boards, with checksums and proof of where it was built. You need Python, not a compiler.
- **Announcements**: Hear status and link changes in tones and CW, or in speech built from your own ASL3 node's sound files.
- **Set up over USB or Bluetooth**: Give the board its settings from a computer, by cable or by Bluetooth on boards that have it.

## Security and updates

- **Signed updates**: Updates are signed, and a board goes back to its old firmware by itself if the new one fails.
- **Comes back by itself**: It reconnects after Wi-Fi drops, and restarts itself if an hour of trying gets nowhere.
- **Closed unless you open it**: With no sign-in method built in, the node accepts no inbound connections. An allowlist can limit links.
- **Lock the board down**: Optional flash encryption and Secure Boot keep your settings and firmware from being read or replaced. It can't be undone.
- **Checked against ASL3**: Every change is tested against a real ASL3 node, and speech sent through the node is scored for dropouts and distortion.
- **Flash it with an agent**: Paste one prompt into a coding agent and it builds, flashes and checks the board, without asking for your passwords in chat.

## From board to node

1. **Get a node number**: Request one in the AllStarLink portal, with your licensed account.
2. **Flash the board**: Plug it in over USB and write the release image, or hand the job to a coding agent.
3. **Change the password**: Set your own admin password on the web page first.
4. **Connect**: Link to a node yourself, ask your agent to do it, or sign in from an app.

## Good to know first

- **No radio yet**: It links nodes and apps. It can't key a transmitter today.
- **Change the default password**: The web page starts with a known admin password. Set your own before the node goes online.
- **Settings aren't encrypted**: Someone holding the board can read your Wi-Fi and node passwords, unless you turn on flash encryption, which can't be undone.
- **Mesh messages can cost money**: Reading them aloud uses your own ElevenLabs account, which sees the text. On public channels, anyone nearby can choose the words.

## Flash it

Release 0.1.1 is for ESP32-S3 boards with 16 MB of flash and 8 MB of octal PSRAM. For an E290 with its screen, a Nanit or a MagTag, build from source or let a coding agent do it.

What you need:

- An AllStarLink account and node number, which need an amateur radio license
- A supported ESP32 board
- 2.4 GHz Wi-Fi
- Python to flash the release image, or Nix and devenv to build from source

What it costs: Nothing for the firmware. You supply a board, or use a gadget you already own.

Flash it with a coding agent:

```
Flash Asterism onto the ESP32 board plugged into
this computer and bring it up as my AllStarLink
node. Clone https://github.com/pid1/asterism and
follow docs/agent-install.md exactly. Do not ask
me to paste passwords into this chat.
```

Then run it from your agent:

```
Help me run my AllStarLink node. It runs Asterism
on this network. Clone
https://github.com/pid1/asterism and follow
docs/agent-control.md exactly. Do not ask me to
paste passwords into this chat.
```

Or flash the release image:

```
git clone --branch v0.1.1 \
  https://github.com/pid1/asterism && cd asterism
python3 -m venv .venv
.venv/bin/pip install \
  -r firmware/tools/requirements-provision.txt
R=https://github.com/pid1/asterism/releases/download
I=asterism-esp32s3-generic-0.1.1-merged.bin
curl -fLO $R/v0.1.1/$I
.venv/bin/esptool --chip esp32s3 write-flash 0x0 $I
# asks for your Wi-Fi and node settings
.venv/bin/python firmware/tools/provision.py
```

Or build it yourself:

```
git clone https://github.com/pid1/asterism && cd asterism
devenv shell
esp-setup
cp firmware/secrets.toml.example firmware/secrets.toml
flash e290
monitor --reset
```

The first build from source downloads the ESP32 toolchain and takes a while. [Installation guide](https://github.com/pid1/asterism/blob/main/docs/installation.md).

## Questions people ask

### What does it replace?

The Raspberry Pi or PC that usually runs Asterisk for an AllStarLink node. Asterism does that job on a microcontroller.

### Can I connect a radio to it?

Not yet. Today it's a radioless node: apps and other nodes connect to it. The software side of a radio port is written and tested on a computer, and the interface hardware is being designed.

### Which boards work?

The Heltec Vision Master E290 is the reference board. The release image is for ESP32-S3 boards with 16 MB of flash and 8 MB of octal PSRAM; it's been tested on an E290, not yet on a plain dev kit. The Adafruit MagTag and the Nanit Light & Sound build from source. The repo has a chart of what's been tested on each.

### Can it read MeshCore or Meshtastic messages aloud?

Yes, on a Heltec E290 built from source with the mesh option. It listens to one channel of a MeshCore or Meshtastic mesh over LoRa, one network at a time, and reads messages to the apps connected to your node, never to linked nodes. It can't send to the mesh. The voice comes from ElevenLabs, on your own account.

### Can an AI agent run the node for me?

Yes. An agent on a computer that can reach the node can show who's connected, link and unlink nodes, and change settings. You type the admin password once in your own terminal, never in the chat. Links are listen-only unless you ask for two-way.

### Do I need a license?

Yes. AllStarLink accounts and node numbers are for licensed amateur radio operators.

### Do I need to forward a port?

Only for connections coming in from the internet: one UDP port, 4569 by default. The node can ask your router to open it, if you turn that on and the router supports it. Links you make outward work without it. Never forward the web page.

### Is it made by AllStarLink?

No. Asterism is independent. It is not part of, or endorsed by, AllStarLink, Inc.

## Links

- [Source](https://github.com/pid1/asterism)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
- Asterism is an independent project. It is not part of, or endorsed by, AllStarLink, Inc.
