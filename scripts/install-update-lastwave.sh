#!/usr/bin/env bash
set -Eeuo pipefail

readonly SCRIPT_URL="https://raw.githubusercontent.com/SwaroopSRP/lastwave-arch/main/scripts/update_lastwave"
readonly install_dir="${HOME}/.local/bin"
readonly install_path="${install_dir}/update_lastwave"

command -v curl >/dev/null 2>&1 || {
    printf 'Installer: curl is required. Install it with your package manager and retry.\n' >&2
    exit 1
}

mkdir -p "$install_dir"
tmpfile="$(mktemp)"
trap 'rm -f -- "$tmpfile"' EXIT

printf 'Downloading the LastWave updater...\n'
curl --fail --silent --show-error --location --retry 3 "$SCRIPT_URL" --output "$tmpfile"

[[ -s "$tmpfile" ]] || {
    printf 'Installer: downloaded updater is empty.\n' >&2
    exit 1
}

install -m 0755 "$tmpfile" "$install_path"
printf 'Installed updater to %s\n' "$install_path"

shell_name="${SHELL##*/}"
config_file=""
path_line=""

case "$shell_name" in
    fish)
        config_file="${XDG_CONFIG_HOME:-$HOME/.config}/fish/config.fish"
        path_line='fish_add_path "$HOME/.local/bin"'
        ;;
    bash)
        config_file="$HOME/.bashrc"
        path_line='export PATH="$HOME/.local/bin:$PATH"'
        ;;
    zsh)
        config_file="$HOME/.zshrc"
        path_line='export PATH="$HOME/.local/bin:$PATH"'
        ;;
    *)
        printf 'Your default shell (%s) is not one of the shells handled automatically.\n' "$shell_name"
        printf 'Add %s to your PATH using your shell configuration.\n' "$install_dir"
        ;;
esac

if [[ -n "$config_file" ]]; then
    mkdir -p "$(dirname "$config_file")"
    touch "$config_file"

    if ! grep -Fqx "$path_line" "$config_file"; then
        {
            printf '\n# Added by the LastWave updater installer\n'
            printf '%s\n' "$path_line"
        } >> "$config_file"
        printf 'Added ~/.local/bin to PATH in %s\n' "$config_file"
    else
        printf '~/.local/bin is already configured in %s\n' "$config_file"
    fi
fi

printf '\nInstallation complete. Restart your terminal (or reload your shell config), then run:\n'
printf '  update_lastwave\n'
