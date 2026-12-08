"""Decides what to build: the newest patch of each PHP minor, unless the last release already has them all."""
import json
import os
import urllib.error
import urllib.request

MINORS = ["8.2", "8.3", "8.4", "8.5"]


def read(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


versions = [read(f"https://www.php.net/releases/index.php?json&version={m}")["version"] for m in MINORS]

released = []
for minor in MINORS:
    try:
        released.append(read(f"{os.environ['RELEASE_URL']}/version_{minor.replace('.', '')}.json")["php-version"])
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise

build = os.environ.get("FORCE") == "true" or released != versions
print("newest:", versions, "released:", released, "build:", build)
with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    output.write(f"versions={json.dumps(versions)}\nbuild={'true' if build else 'false'}\n")
