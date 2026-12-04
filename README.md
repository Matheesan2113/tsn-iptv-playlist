# TSN IPTV Playlist

Filtered playlist containing only TSN (The Sports Network) channels from the [iptv-org/iptv](https://github.com/iptv-org/iptv) repository.

## 📺 Playlist URL

```
https://raw.githubusercontent.com/Matheesan2113/tsn-iptv-playlist/main/tsn-playlist.m3u
```

## 📋 Included Channels

- **TSN1** (1080p) [Not 24/7]
- **TSN2** (1080p) [Not 24/7]
- **TSN3** (1080p) [Not 24/7]
- **TSN4** (720p) [Not 24/7]
- **TSN5** (1080p) [Not 24/7]
- **TSN The Ocho**

## 🎯 How to Use

1. Copy the raw playlist URL above (update YOUR_USERNAME with your GitHub username)
2. Paste it into any IPTV player that supports M3U playlists:
   - VLC Media Player
   - Kodi
   - Perfect Player
   - TiviMate
   - etc.

## 🔄 Updates

This playlist is manually filtered from the upstream [iptv-org/iptv](https://github.com/iptv-org/iptv) repository.

To update:
```bash
# Download latest playlist
curl -L "https://iptv-org.github.io/iptv/index.m3u" -o iptv-full.m3u

# Run filter script
python3 filter_tsn.py

# Commit and push changes
git add tsn-playlist.m3u
git commit -m "Update TSN playlist"
git push
```

## ⚖️ Legal

This repository contains only filtered links from the [iptv-org/iptv](https://github.com/iptv-org/iptv) repository. All streams are publicly available and no video files are hosted here.

## 📄 License

CC0 - Public Domain

---

Maintained by [Matheesan Manokaran](https://matheesan.ca).
