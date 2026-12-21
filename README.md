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

### Watch TV
1. Open the [live demo](https://zulhelmemdanishashraf7-max.github.io/IPTV-Home/) in Chrome, Edge, Firefox, or Safari. On Android you can use the app instead (see below).
2. Wait a few seconds. The channel list loads and the channels appear as cards.
3. Tap a channel card. The full-screen player opens and starts playing.
4. Tap **← Back** (or press Esc) to return to the homepage.

### Find channels
- Type in the **search box** at the top to find a channel by name.
- Tap a **category chip** (News, Sports, Movies…) to see only that group.
- Tap the **♥ Favorite** button in the player to save a channel. Favorites and recently watched show as rows on the homepage.

### Add your own channel
1. Tap **⚙ Settings**.
2. Under **Add a channel**, paste a direct stream link (usually ending in `.m3u8`) and optionally give it a name.
3. Tap **Play only** to watch it once, or **Save & play** to keep it in **My channels**.
4. To remove a saved channel, open Settings and tap **Delete** next to it.

### Load a different playlist
1. Tap **⚙ Settings**.
2. Under **Playlist**, paste an M3U / M3U8 link, or tap **Choose file** to upload one from your device.
3. Tap **Load playlist**. The homepage updates with the new channels.

### On Android
Install the app from the [latest release](https://github.com/zulhelmemdanishashraf7-max/IPTV-Home/releases/tag/apk-latest) (see the section below). It works the same way as the website.

### If a channel won't play
- Try another channel. Free streams often go offline or block other sites.
- Check that the link is a real stream, not a website address.
- Check your internet connection.

## Android app (APK)

GitHub builds an Android APK automatically from this repo (Capacitor + GitHub Actions).

1. Open the **Releases** page of this repo and download `IPTV-Home.apk` from the **IPTV Home APK (latest)** release. You can also find it under **Actions → Build APK → Artifacts**.
2. Open the file on your Android phone and allow installing from this source when asked.
3. Open **IPTV Home**. It works like the website.

The APK is rebuilt each time `index.html` changes on `main`. It is a debug build, so Android may show a warning when installing.

## Main TV1, TV2, Okey dan Berita RTM (versi komputer)

Saluran RTM hanya dimainkan jika permintaan membawa "referrer" daripada pemain rasmi RTM, yang tidak boleh dihantar oleh laman web biasa. Untuk itu, repo ini ada pelayan kecil di komputer anda:

1. Pasang [Python](https://www.python.org/downloads/) (tandakan *Add python.exe to PATH*).
2. Muat turun `index.html`, `proxy_server.py` dan `Mula-IPTV.bat` ke satu folder.
3. Klik dua kali `Mula-IPTV.bat`. Pelayar terbuka di `http://127.0.0.1:8080`.
4. Untuk telefon pada WiFi yang sama, guna `Mula-IPTV-Telefon.bat` dan buka alamat yang dipaparkan.

Pelayan ini hanya menghantar pengepala yang dinyatakan oleh senarai M3U itu sendiri. Gunakan komputer dengan IP Malaysia. Laman live demo dan APK tidak boleh guna proksi ini.

## Tips and limits

- A stream link must be the real video stream (usually ending in `.m3u8`), not a website address.
- Many free channels go offline or block other sites from playing them. If one doesn't play, try another.
- On the live demo (https), only https streams can play. Open the file locally if you need http streams.
- Raw `.ts`, RTMP, and `udp://` links can't play in a browser.

## Built with

Plain HTML, CSS, and JavaScript, plus [hls.js](https://github.com/video-dev/hls.js) for HLS streams.

## Legal note

This app doesn't include or provide any channels. Only use streams and playlists you are allowed to watch.
