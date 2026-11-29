# LastWave Desktop for Arch Linux

Unofficial Arch Linux package for [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop), a desktop audio streaming app for YouTube Music with Last.fm scrobbling, lossless addons and additional audio features.

## Package

- **Package name:** `lastwave-desktop-bin`
- **Architecture:** `x86_64`
- **Upstream:** [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop)
- **Packaging:** Repackages the upstream Debian package for Arch Linux.

<!-- LASTWAVE-STATUS:START -->
### Package status

- **Last checked:** 2026-11-29 15:04 UTC
- **Package version:** 2.6.1
- **Latest upstream:** 2.6.1
- **Status:** Up to date (or package is ahead)
<!-- LASTWAVE-STATUS:END -->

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


## Installation

Download the latest x86_64 Arch Linux package from
[GitHub Releases](https://github.com/SwaroopSRP/lastwave-arch/releases/latest).

Download the `.pkg.tar.zst` package, then install it:

```bash
sudo pacman -U ./lastwave-desktop-bin-<version>-x86_64.pkg.tar.zst
```

To verify the download, download the accompanying `.sha256` file
and run:

```bash
sha256sum -c lastwave-desktop-bin-2.6.1-1-x86_64.pkg.tar.zst.sha256
```

The package is unofficial and community-maintained.


## Updates

Manage updates through pacman or your AUR helper or from this repository.

Do not use LastWave's built-in updater when installed through this package, as it may bypass package management.

## Disclaimer

This is a community-maintained package and is not affiliated with or endorsed by the LastWave Desktop developers.
