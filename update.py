"""Point Casks/fetchcord.rb at the latest FetchCord release.

Run by .github/workflows/update.yml. Changes nothing unless the release has
both Mac files.
"""
import pathlib
import re
import urllib.request

RELEASES = "https://github.com/fetchcord/FetchCord/releases"
CASK = pathlib.Path(__file__).with_name("Casks") / "fetchcord.rb"


def get(url):
    return urllib.request.urlopen(url, timeout=60)


version = re.fullmatch(r".*/releases/tag/v(\d+\.\d+\.\d+)", get(f"{RELEASES}/latest").url).group(1)
sums = get(f"{RELEASES}/download/v{version}/SHA256SUMS").read().decode()
cask = re.sub(r'version "[^"]+"', f'version "{version}"', CASK.read_text(), count=1)
for block, arch in (("on_arm", "aarch64"), ("on_intel", "x86_64")):
    name = re.escape(f"fetchcord-v{version}-{arch}-apple-darwin.dmg")
    found = re.search(rf"^([0-9a-f]{{64}}) [ *]{name}$", sums, re.M)
    if not found:
        raise SystemExit(f"{version} has no Mac file for {arch} yet; trying again later")
    cask, changed = re.subn(rf'({block} do\s+sha256 ")[0-9a-f]+', rf"\g<1>{found.group(1)}", cask)
    assert changed == 1, block
CASK.write_text(cask)
print(f"the cask is at {version}")
