---
title: "Asterism: AllStarLink Node on an ESP32, No Raspberry Pi"
url: https://asterism.pid1.space/
description: "Open source Rust firmware that runs an AllStarLink node on an ESP32 board, with no Asterisk and no Linux. Flash it and control it from your AI agent."
---

# Your AllStarLink node, minus the Raspberry Pi

Run an AllStarLink node with no Asterisk, no Linux and no Raspberry Pi. Asterism is open source Rust firmware for ESP32 boards that registers with AllStarLink, takes connections from apps and links to other nodes.

- Open source
- Runs on ESP32
- Written in Rust

Early development. There's no packaged release yet, so you build it from source, and it has no radio interface yet.

## Small board, full node

- **A real node over Wi-Fi**: Registers with AllStarLink, and bridges up to eight connections from apps and other nodes.
- **Run it from your agent**: Ask your agent who's connected, link a node, drop a link or change a setting. It works from any computer that can reach the node and log in, and listens only unless you ask to talk.
- **A web page for settings**: Check status, link nodes, add accounts and change settings from a browser on your own network.

## As a node

- **Links with the usual commands**: Connect and disconnect with the DTMF commands you know, like `*3` and `*1`, and accept links from other nodes.
- **Works with apps**: Accepts IAX clients and AllStarLink app sign-ins, including Pocket Shack.

## On the board

- **Status you can read across the room**: On boards with e-ink, the screen shows your call, node number, registration and who's connected. It keeps showing with no glow at night.
- **Boards from a MagTag to a night light**: Runs on the Heltec Vision Master E290, generic ESP32-S3 boards with 16 MB flash and 8 MB PSRAM, the Adafruit MagTag and the Nanit Light & Sound.
- **Announcements**: Hear status and link changes in tones and CW, or in speech built from your own ASL3 node's sound files.
- **Set up over USB or Bluetooth**: Give the board its settings from a computer, or from a phone on boards with Bluetooth.

## Security and updates

- **Signed updates**: Updates are signed, and a board goes back to its old firmware by itself if the new one fails.
- **Closed unless you open it**: With no sign-in method built in, the node accepts no inbound connections. An allowlist can limit links.
- **Checked against ASL3**: A real ASL3 node is the reference the tests compare against.
- **Flash it with an agent**: Paste one prompt into a coding agent and it builds, flashes and checks the board, without asking for your passwords in chat.

## From board to node

1. **Get a node number**: Request one in the AllStarLink portal, with your licensed account.
2. **Flash the board**: Plug it in over USB and run one command, or hand the job to a coding agent.
3. **Change the password**: Set your own admin password on the web page first.
4. **Connect**: Link to a node yourself, ask your agent to do it, or sign in from an app.

## Good to know first

- **No radio yet**: It links nodes and apps. It can't key a transmitter today.
- **Change the default password**: The web page starts with a known admin password. Set your own before the node goes online.
- **Settings aren't encrypted**: Someone holding the board can read your Wi-Fi and node passwords, unless you turn on flash encryption, which can't be undone.

## Build and flash it

There's no packaged release yet. A coding agent can flash the board and then run the node for you, or you can do it by hand.

What you need:

- An AllStarLink account and node number, which need an amateur radio license
- A supported ESP32 board
- Nix and devenv to build it, or a coding agent to do it for you
- 2.4 GHz Wi-Fi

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

Or flash it by hand:

```
git clone https://github.com/pid1/asterism && cd asterism
devenv shell
esp-setup
cp firmware/secrets.toml.example firmware/secrets.toml
flash e290
monitor --reset
```

The first build downloads the ESP32 toolchain and takes a while. [Installation guide](https://github.com/pid1/asterism/blob/main/docs/installation.md).

## Questions people ask

### What does it replace?

The Raspberry Pi or PC that usually runs Asterisk for an AllStarLink node. Asterism does that job on a microcontroller.

### Can I connect a radio to it?

Not yet. Today it's a radioless node: apps and other nodes connect to it. A radio interface is planned.

### Which boards work?

The Heltec Vision Master E290 is the reference board. Generic ESP32-S3 boards with 16 MB of flash and 8 MB of PSRAM, the Adafruit MagTag and the Nanit Light & Sound also have builds. The repo has a chart of what's been tested on each.

### Can an AI agent run the node for me?

Yes. An agent on a computer that can reach the node can show who's connected, link and unlink nodes, and change settings. You type the admin password once in your own terminal, never in the chat. Links are listen-only unless you ask for two-way.

### Do I need a license?

Yes. AllStarLink accounts and node numbers are for licensed amateur radio operators.

### Do I need to forward a port?

Only for connections coming in from the internet: one UDP port, 4569 by default. Links you make outward work without it. Never forward the web page.

### Is it made by AllStarLink?

No. Asterism is independent. It is not part of, or endorsed by, AllStarLink, Inc.

## Links

- [Source](https://github.com/pid1/asterism)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
- Asterism is an independent project. It is not part of, or endorsed by, AllStarLink, Inc.
