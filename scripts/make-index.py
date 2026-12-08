"""Writes versions.json and version_XY.json in the format the app reads."""
import hashlib
import json
import pathlib
import re
import sys

folder = pathlib.Path(sys.argv[1])
found = {}
for archive in sorted(folder.glob("php-*-macos-aarch64.tar.gz")):
    full, kind = re.fullmatch(r"php-([\d.]+)-(cli|fpm|xdebug)-macos-aarch64\.tar\.gz", archive.name).groups()
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    found.setdefault(full, {})[kind] = {"file": archive.name, "sha256": digest}

files = {}
for full, artifacts in found.items():
    assert {"cli", "fpm", "xdebug"} <= artifacts.keys(), f"{full} is incomplete"
    minor = full.rsplit(".", 1)[0]
    files[minor] = f"version_{minor.replace('.', '')}.json"
    (folder / files[minor]).write_text(json.dumps(
        {"php-version": full, "artifacts": {"macos-aarch64": artifacts}}, indent=2))

assert files, "nothing to publish"
(folder / "versions.json").write_text(json.dumps({"version-files": files}, indent=2))
