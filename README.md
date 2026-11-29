# LastWave Desktop for Arch Linux

Unofficial Arch Linux package for [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop), a desktop audio streaming app for YouTube Music with Last.fm scrobbling, lossless addons and additional audio features.

## Package

- **Package name:** `lastwave-desktop-bin`
- **Architecture:** `x86_64`
- **Upstream:** [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop)
- **Packaging:** Repackages the upstream Debian package for Arch Linux.

## Build

Install the required build tools:

```bash
sudo pacman -S --needed base-devel
```

Clone this repository and build the package:

```bash
git clone https://github.com/SwaroopSRP/lastwave-arch.git
cd lastwave-arch/packaging/lastwave-desktop-bin
makepkg -si
```

`makepkg` downloads the upstream release, verifies its checksum, and builds the Arch package.

## Updates

Manage updates through pacman or your AUR helper.

Do not use LastWave's built-in updater when installed through this package, as it may bypass package management.

## Disclaimer

This is a community-maintained package and is not affiliated with or endorsed by the LastWave Desktop developers.
