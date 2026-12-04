
#!/usr/bin/env python3

import configparser
import json
import pathlib
import subprocess
import sys
import tempfile


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def get_elf_dependencies(path):
    try:
        output = run("readelf", "-d", str(path))
    except subprocess.CalledProcessError:
        return []

    import re

    return sorted(set(
        re.findall(r"Shared library: \[(.*?)\]", output)
    ))


def inspect_deb(deb_path):
    deb = pathlib.Path(deb_path).resolve()

    if not deb.is_file():
        raise FileNotFoundError(deb)

    metadata = {}

    for field in (
        "Package",
        "Version",
        "Architecture",
        "Installed-Size",
        "Depends",
        "Description",
        "Maintainer",
    ):
        try:
            metadata[field.lower().replace("-", "_")] = run(
                "dpkg-deb", "-f", str(deb), field
            )
        except subprocess.CalledProcessError:
            metadata[field.lower().replace("-", "_")] = None

    with tempfile.TemporaryDirectory(prefix="lastwave-inspect-") as tmp:
        root = pathlib.Path(tmp)

        subprocess.run(
            ["dpkg-deb", "-x", str(deb), str(root)],
            check=True,
        )

        files = []
        executables = []
        elf_binaries = []
        elf_dependencies = {}
        shared_libraries = []
        desktop_entries = []
        icons = []

        for path in root.rglob("*"):
            if not path.is_file():
                continue

            relative = "/" + str(path.relative_to(root))
            files.append(relative)

            with path.open("rb") as f:
                magic = f.read(4)

            is_elf = magic == b"\x7fELF"

            if is_elf:
                elf_binaries.append(relative)
                elf_dependencies[relative] = get_elf_dependencies(path)

                if path.suffix == ".so" or ".so." in path.name:
                    shared_libraries.append(relative)

                if path.stat().st_mode & 0o111:
                    executables.append(relative)

            if path.suffix == ".desktop":
                parser = configparser.ConfigParser(
                    interpolation=None,
                    strict=False,
                )
                parser.read(path)

                entry = dict(parser["Desktop Entry"]) if parser.has_section(
                    "Desktop Entry"
                ) else {}

                desktop_entries.append({
                    "path": relative,
                    "name": entry.get("name"),
                    "exec": entry.get("exec"),
                    "icon": entry.get("icon"),
                    "categories": entry.get("categories"),
                })

            if (
                path.suffix.lower() in (".png", ".svg", ".ico")
                and "/icons/" in relative
            ):
                icons.append(relative)

        report = {
            "metadata": metadata,
            "files": sorted(files),
            "executables": sorted(executables),
            "elf_binaries": sorted(elf_binaries),
            "shared_libraries": sorted(shared_libraries),
            "desktop_entries": desktop_entries,
            "icons": sorted(icons),
            "elf_dependencies": elf_dependencies,
        }

        return report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} package.deb")

    try:
        result = inspect_deb(sys.argv[1])
        print(json.dumps(result, indent=2))
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Inspection failed: {exc}")
