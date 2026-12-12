# Flight Time – Legal Pages

Official legal information repository for the **Flight Time** app (Innovative Aviation), on iOS and Android.

This repository hosts the public legal documents required for App Store submission and user transparency:

- [Privacy Policy](https://gianluigi67.github.io/flighttime-legal/privacy.html)
- [Terms of Use](https://gianluigi67.github.io/flighttime-legal/terms.html)

## 📜 Privacy Policy
The full, current policy (Italian and English) is [privacy.html](https://gianluigi67.github.io/flighttime-legal/privacy.html); it prevails over this summary.
In short: the app uses account data, optional profile details, precise location (nearby crew and local events), chat messages and event content, stored with Firebase (Google).
Payments go through Apple (StoreKit) on iPhone and Google Play Billing on Android; the developer never sees payment data.
No advertising tracking, and no data is sold or shared with data brokers.

## ⚖️ Terms of Use
The app is provided *“as is”*, without any warranty of any kind.
Use of the app implies acceptance of these terms.  
The developer is not responsible for errors, data loss, or malfunctions.
All trademarks are the property of their respective owners.

---

© 2025 *Flight Time* – Innovative Aviation  
All rights reserved.

## 🎵 Aletheia Music song list

`music/manifest.json` is read by the app at most once every 24 hours, and no sooner than 6 hours after a failed attempt:
on iPhone when Aletheia Music is opened, on Android when the app starts and when Aletheia Music is opened.
The list itself may come over cellular data. Songs shipped inside the app are listed too, so the list also sets the order.

To add a song without an app update:
1. Put the AAC file in `music/` as `NN-song-slug.m4a` (audio copied from the master, never re-encoded).
2. Add an entry: `id` (file name without `.m4a`), `title`, `file`, `bytes` (exact size) and `sha256` (lowercase).
3. Commit and push **the `.m4a` together with the list**, then check that every listed file opens on the live site (a list without its files means every download fails).
   The app downloads new songs only on unmetered (Android) or not expensive and not constrained (iPhone) networks, usually Wi-Fi, and keeps a file only if size and SHA-256 match.

A wrong field makes the app ignore the whole list, so check it before pushing: `python3 music/check_manifest.py` (GitHub runs it on every push to `music/`).
