"""Copies the PHP versions that were not rebuilt from the last release into the new one."""
import hashlib
import json
import pathlib
import shutil
import sys

previous, folder = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])

for minor, name in json.loads((previous / "versions.json").read_text())["version-files"].items():
    if any(folder.glob(f"php-{minor}.*-cli-*.tar.gz")):
        continue
    entry = json.loads((previous / name).read_text())
    for artifact in entry["artifacts"]["macos-aarch64"].values():
        source = previous / artifact["file"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == artifact["sha256"], f"{source.name} is damaged"
        shutil.copy(source, folder)
    shutil.copy(previous / f"php-{entry['php-version']}-licenses.tar.gz", folder)
    print("kept", entry["php-version"])
