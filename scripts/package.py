"""Package the native theme and the optional tab styles."""

import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile


root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--signed-xpi", type=Path)
args = parser.parse_args()

theme = root / "theme"
manifest = json.loads((theme / "manifest.json").read_text())
stem = f"chrome-classic-blue-faithful-{manifest['version']}"
guide = root / "chrome-classic-blue-faithful-description.md"
css, = re.findall(r"^```css\n(.*?)^```$", guide.read_text(), re.MULTILINE | re.DOTALL)
dist = root / "dist"
dist.mkdir(exist_ok=True)

if args.signed_xpi:
    xpi = args.signed_xpi.read_bytes()
    with ZipFile(BytesIO(xpi)) as archive:
        if json.loads(archive.read("manifest.json")) != manifest:
            parser.error("The XPI manifest does not match this theme and version.")
        if not any(name.lower().startswith("meta-inf/") and
                   name.lower().endswith((".rsa", ".sig")) for name in archive.namelist()):
            parser.error("The XPI has no signature entries.")
    xpi_name = f"{stem}.xpi"
    bundle = dist / f"{stem}-signed-distribution.zip"
else:
    buffer = BytesIO()
    with ZipFile(buffer, "w", ZIP_DEFLATED) as archive:
        for name in ("manifest.json", "LICENSE.txt"):
            archive.write(theme / name, name)
    xpi = buffer.getvalue()
    xpi_name = f"{stem}-unsigned.xpi"
    (dist / xpi_name).write_bytes(xpi)
    bundle = dist / f"{stem}-unsigned-distribution.zip"

with ZipFile(bundle, "w", ZIP_DEFLATED) as archive:
    archive.writestr(xpi_name, xpi)
    archive.write(guide, guide.name)
    archive.writestr("chrome/userChrome.css", css)
print(bundle)
