---
title: "PL2303G macOS driver, open source, no system extension"
url: https://pl2303g-macos-userspace-driver.pid1.space/
description: "Open source userspace driver for Prolific PL2303G USB serial cables (PL2303GC, 067b:23a3) on macOS. One Python file on libusb. No kext, no system extension."
---

# A PL2303G cable on macOS, with no system driver

An open source driver for Prolific PL2303G USB serial cables on macOS. It is one Python file on libusb, so a cable that shows up with no serial port works without a kernel extension, a system extension or a vendor app.

- BSD 2-Clause
- One Python file
- Nothing installed into macOS

Tested with one PL2303GC cable at 9600 baud on macOS 27. Other PL2303G chips and settings follow FreeBSD's driver and are untested.

## What you can check for yourself

- **Tests that need no cable**: The tests run against a fake USB device and check every request the driver sends.

## The port

- **No system driver**: Opens the cable over USB from your own program, so there is no kernel extension, system extension or vendor app to approve.
- **Stands in for pyserial**: write, read, in_waiting, flush and close behave like pyserial's Serial, so code written for a serial port can take this object instead.

## The project

- **A command to check the cable**: python -m pl2303g finds the cable, opens it and prints the settings the chip reports back.
- **One file to read**: About 230 lines of Python with the license at the top. Copy it next to a script, or install it with pip.

## And the details

- **Line settings**: Sets the baud rate, data bits, parity and stop bits when it opens the cable.
- **DTR and RTS**: Sets both output lines when it opens, and lets a program change them afterwards.

## What it doesn't do

- **It is not a serial port**: Nothing appears in /dev, so programs that ask for a port name, such as screen or minicom, can't use it. Your code has to import it.
- **One tested setup**: A PL2303GC cable, 067b:23a3, at 9600 baud with 8 data bits, no parity and 1 stop bit. The other PL2303G chips are untested.
- **No input lines, flow control or break**: CTS, DSR, DCD and RI are not read, hardware flow control is switched off, and there is no break signal.
- **Reads poll the cable**: That suits request and reply protocols, such as programming a radio. It is not meant for fast streaming.
- **Older PL2303 chips are different**: The HX and TA chips use other requests and are not supported. macOS already has a driver for several of them.

## Install it

Install libusb, then the driver. The last line checks that it can open your cable.

What you need:

- A Mac with Python 3.9 or newer
- libusb, from Homebrew
- A PL2303G cable, such as USB ID 067b:23a3
- Code that can import a Python module in place of a serial port

What it costs: Free. It runs on your Mac and uses no service.

Install:

```
brew install libusb
pip install git+https://github.com/pid1/pl2303g-macos-userspace-driver
```

Check the cable:

```
python -m pl2303g
```

Then import pl2303g in your own code where it would open a serial port. [README](https://github.com/pid1/pl2303g-macos-userspace-driver#readme).

## Questions

### Why does my PL2303 cable show no serial port on macOS?

Newer cables use a PL2303G chip, such as the PL2303GC with USB ID 067b:23a3. The serial driver built into macOS 27.0.1 does not list that ID, so the cable appears in System Information as USB-Serial Controller and no /dev/cu.usbserial port is made.

### How do I know which chip my cable has?

Open System Information, choose USB, and select USB-Serial Controller. A Vendor ID of 0x067b with a Product ID of 0x23a3, 0x23b3, 0x23c3, 0x23d3, 0x23e3 or 0x23f3 is a PL2303G chip.

### Does it create a /dev/cu port?

No. It is a Python module that a program imports. Programs that need a port name, such as screen, minicom or CHIRP's own window, can't use it.

### Is it a replacement for Prolific's PL2303 Serial app?

Only for code that can import it. Prolific's app installs a system extension that gives every program a serial port. This driver installs nothing into macOS and serves one program at a time.

### Can I use it with code written for pyserial?

Usually, if you can pass in the port object. It has write, read, in_waiting, flush, reset_input_buffer, dtr, rts and close. It has no break signal and does not read CTS or DSR.

### Does it work on Linux or Windows?

It is untested there. Linux has had a kernel driver for these chips for years, so there is little reason to use this one.

### What has it been used for?

Programming an AnyTone AT-778UV mobile radio through CHIRP's driver. It read and wrote the radio's memory in 810 blocks each way, and the image read back matched what was written.

## Links

- [Source](https://github.com/pid1/pl2303g-macos-userspace-driver)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 2-Clause.
- An independent project. It is not made or endorsed by Prolific Technology Inc.
