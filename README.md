# LastWave Desktop for Arch Linux

Unofficial Arch Linux package for [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop), a desktop audio streaming app for YouTube Music with Last.fm scrobbling, lossless addons and additional audio features.

## Package

- **Package name:** `lastwave-desktop-bin`
- **Architecture:** `x86_64`
- **Upstream:** [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop)
- **Packaging:** Repackages the upstream Debian package for Arch Linux.

<!-- LASTWAVE-STATUS:START -->
### Package status

- **Last checked:** 2026-12-04 11:23 UTC
- **Package version:** 2.6.2
- **Latest upstream:** 3.0.0
- **Status:** Update available; packaging did not complete successfully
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

To verify the download, download the accompanying `.sha256` file and run the checksum command with the downloaded checksum filename:

```bash
sha256sum -c lastwave-desktop-bin-<version>-x86_64.pkg.tar.zst.sha256
```

The package is unofficial and community-maintained.

## Updating

### Automatic updater command

This repository provides `update_lastwave`, a small updater script that checks the latest GitHub package release and:

- compares it with the installed package version;
- skips the download when LastWave is already current;
- downloads the package and its SHA-256 checksum only when an update is available;
- verifies the checksum before installation;
- installs through pacman and removes temporary downloaded files afterward.

Install the command (requires `curl`). These commands work from Fish, Bash, and Zsh:

```sh
curl -fsSL -o install-update-lastwave.sh https://raw.githubusercontent.com/SwaroopSRP/lastwave-arch/main/scripts/install-update-lastwave.sh
bash install-update-lastwave.sh
rm install-update-lastwave.sh
```

Restart your terminal or reload your shell configuration, then run:

```sh
update_lastwave
```

The updater is written in Bash, but it can be launched from Fish, Bash, Zsh, or another shell that can execute Bash scripts. The installer detects your default shell and adds `~/.local/bin` to the appropriate configuration when needed:

| Shell | Configuration file |
|---|---|
| Fish | `~/.config/fish/config.fish` |
| Bash | `~/.bashrc` |
| Zsh | `~/.zshrc` |

For other shells, add `~/.local/bin` to your PATH manually. The updater requires `curl`, `jq`, `pacman`, `vercmp`, and `sha256sum` (available on a standard Arch system with `jq` installed).

You can also add `update_lastwave` to your own system-upgrade function or alias.

**Do not use LastWave's built-in updater when installed through this package, as it may bypass package management.**

## Disclaimer

This is a community-maintained package and is not affiliated with or endorsed by the LastWave Desktop developers.
