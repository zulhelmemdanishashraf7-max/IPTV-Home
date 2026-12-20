# 📺 IPTV Home

A simple, clean IPTV player that runs entirely in your browser. No install, no account, no server: just one `index.html` file.

**Live demo:** https://zulhelmemdanishashraf7-max.github.io/IPTV-Home/

![Home](screenshots/home.png)

## Features

- **Clean homepage:** a hero banner for the channel you watched last, category chips, and rows of channel cards with logos.
- **Load any playlist:** paste an M3U / M3U8 link or upload a playlist file. It loads a free Malaysia channel list by default.
- **Watch from a URL:** paste a direct stream link (`.m3u8`, `.mp4`, `.webm`) and play it right away, or save it to **My channels**.
- **Search and filter:** find channels by name, or tap a category chip to see only that group.
- **Favorites and recently watched:** saved in your browser, so they're still there next time.
- **Full-screen player:** HLS playback through [hls.js](https://github.com/video-dev/hls.js), with a strip of more channels from the same group and a clear message when a stream is offline.
- **Works on phone and computer:** the layout adjusts to any screen size.

## Screenshots

| Search | Settings |
|---|---|
| ![Search](screenshots/search.png) | ![Settings](screenshots/settings.png) |

| Mobile home | Mobile settings |
|---|---|
| <img src="screenshots/mobile-home.png" width="260"> | <img src="screenshots/mobile-settings.png" width="260"> |

*Screenshots use demo channel names for illustration.*

## How to use

1. Open the live demo, or download `index.html` and open it in Chrome, Edge, Firefox, or Safari.
2. Wait a few seconds for the channel list to load, then tap a channel card to watch.
3. To add your own: tap **⚙ Settings**.
   - **Add a channel:** paste a stream link, then choose **Play only** or **Save & play**.
   - **Playlist:** paste an M3U link or choose a file, then tap **Load playlist**.
   - **My channels:** play or delete the links you saved.

## Android app (APK)

GitHub builds an Android APK automatically from this repo (Capacitor + GitHub Actions).

1. Open the **Releases** page of this repo and download `IPTV-Home.apk` from the **IPTV Home APK (latest)** release. You can also find it under **Actions → Build APK → Artifacts**.
2. Open the file on your Android phone and allow installing from this source when asked.
3. Open **IPTV Home**. It works like the website.

The APK is rebuilt each time `index.html` changes on `main`. It is a debug build, so Android may show a warning when installing.

## Tips and limits

- A stream link must be the real video stream (usually ending in `.m3u8`), not a website address.
- Many free channels go offline or block other sites from playing them. If one doesn't play, try another.
- On the live demo (https), only https streams can play. Open the file locally if you need http streams.
- Raw `.ts`, RTMP, and `udp://` links can't play in a browser.

## Built with

Plain HTML, CSS, and JavaScript, plus [hls.js](https://github.com/video-dev/hls.js) for HLS streams.

## Legal note

This app doesn't include or provide any channels. Only use streams and playlists you are allowed to watch.
