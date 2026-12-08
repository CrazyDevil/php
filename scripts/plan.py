"""Decides what to build: every PHP minor whose newest patch is not in the last release yet."""
import json
import os
import urllib.error
import urllib.request

MINORS = ["8.2", "8.3", "8.4", "8.5"]


def read(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


def released(minor):
    try:
        return read(f"{os.environ['RELEASE_URL']}/version_{minor.replace('.', '')}.json")["php-version"]
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
        return None


newest = {m: read(f"https://www.php.net/releases/index.php?json&version={m}")["version"] for m in MINORS}
published = {m: released(m) for m in MINORS}
only = os.environ.get("ONLY", "")
force = os.environ.get("FORCE") == "true"

# The versions that are not built are copied from the last release (carry-over.py).
versions = [only] if only else [newest[m] for m in MINORS if force or newest[m] != published[m]]

print("newest:", newest, "released:", published, "build:", versions)
with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    output.write(f"versions={json.dumps(versions)}\nbuild={'true' if versions else 'false'}\n")
