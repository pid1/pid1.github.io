---
title: "tsundoku: Self-Hosted Ebook Library with KOReader Sync"
url: https://tsundoku.pid1.space/
description: "Open source ebook library for Cloudflare's free tier. OPDS 2.0 catalog, KOReader progress sync and a browser reader that opens at the same paragraph."
---

# A home for the books you keep meaning to read

Upload your ebooks once and read them anywhere. tsundoku serves your library to e-readers, keeps your place in step with KOReader, and opens the same book in your browser at the same paragraph. It runs on Cloudflare's free tier.

- Open source
- Fits a free tier
- For a household

## Start on the e-reader, finish on the couch

- **Every device knows your place**: KOReader saves your position as you read, using its own sync protocol. Open the book on your phone and you're at the same paragraph.
- **Read in the browser**: EPUB, CBZ, MOBI, AZW3 and FB2 open in any browser, with your choice of type, spacing, margins and columns.

## Your library

- **Drop in a book, get a shelf**: Drag a file in and tsundoku reads the title, authors and cover out of it. Search, sort and page through the lot.
- **Works with your e-reader**: Serves an OPDS 2.0 catalog to KOReader, CrossPoint, Thorium and other readers that speak it.

## Reading

- **Pick up in one tap**: The home page resumes the last book on this device and lists what you're reading on the others.
- **Type you can read**: Set books in the publisher's fonts or Atkinson Hyperlegible Next, with light or dark per device.

## Yours alone

- **An account for each reader**: Places are kept per person. An administrator makes the accounts, and nobody can sign themselves up.
- **Books can't run code**: Scripts inside a book never run, so a file from anywhere can't act as you.
- **Free to run**: One Worker, one storage bucket and one database, with the free-tier math written down.

## And the details

- **See where devices disagree**: Administrators can see every device's position in every book, and which are out of step.
- **Opening never loses your place**: Only turning a page saves a new position.
- **An agent can set it up**: Paste the prompt in the README into a coding agent to deploy it for you.

## From upload to reading

1. **Upload**: Drag a book onto the page. The title, authors and cover come from the file.
2. **Find it on your e-reader**: It's in the catalog, ready to download.
3. **Read**: KOReader saves your place as you go.
4. **Carry on anywhere**: Open it in a browser at the same paragraph.

## Good to know first

- **OPDS 2.0 only**: Readers that only speak the older OPDS 1.2 can't browse the catalog.
- **Household size**: It's built for a family's books. A very large library outgrows the free tier.
- **No conversion and no DRM**: Files are stored and served as you uploaded them.

## Set it up

The setup script creates everything on Cloudflare and is safe to run again.

What you need:

- A Cloudflare account, on the free plan
- Node 26 with npm 11.10 or later, for setup
- A domain is recommended, since some e-readers dislike workers.dev addresses

What it costs: Nothing for a household library. Roughly 2,000 to 5,000 EPUBs fit in Cloudflare's free tier.

Deploy to Cloudflare:

```
git clone https://github.com/pid1/tsundoku && cd tsundoku
npm install
npx wrangler login
./scripts/setup.sh
npm run deploy
```

In KOReader:

```
Catalog    https://YOUR-DOMAIN/opds/2.0
Sync       https://YOUR-DOMAIN
```

Save the admin password the script prints: it's shown once. [Setup guide](https://github.com/pid1/tsundoku#install).

## Questions people ask

### What does the name mean?

Tsundoku (積ん読, tsoon-doh-koo) is the Japanese word for buying books and letting them pile up unread.

### Which e-readers work?

Anything that speaks OPDS 2.0, including KOReader, CrossPoint and Thorium. Readers limited to the older OPDS 1.2 can't use the catalog.

### Does it sync with KOReader?

Yes. Set tsundoku as KOReader's custom sync server. The browser reader saves to the same place.

### Is it really free?

The software is open source, and a household library fits Cloudflare's free tier, up to roughly 2,000 to 5,000 EPUBs.

### How is it different from Calibre?

Calibre manages and converts books on your computer. tsundoku is a small online shelf: upload, read and sync. It doesn't convert files.

### Can I share my library publicly?

No. Every page but the sign-in needs an account, and an administrator creates the accounts.

### Does it handle DRM?

No. It serves the files you upload, as they are.

## Links

- [Source](https://github.com/pid1/tsundoku)
- [Support my work](https://ko-fi.com/pid1)
- Made by [Jonathan Roemer](https://pid1.space/). Open source, BSD 3-Clause.
