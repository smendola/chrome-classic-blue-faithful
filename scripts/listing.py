"""Generate AMO metadata and optionally update just the live description."""

import argparse
import base64
import hashlib
import hmac
from http.client import HTTPSConnection
import json
import os
from pathlib import Path
import secrets
import time


def encode(value):
    return base64.urlsafe_b64encode(value).rstrip(b"=")


def token():
    issuer = os.getenv("WEB_EXT_API_KEY")
    secret = os.getenv("WEB_EXT_API_SECRET")
    if not issuer or not secret:
        raise SystemExit("Set WEB_EXT_API_KEY and WEB_EXT_API_SECRET first.")
    now = int(time.time())
    claims = dict(iss=issuer, jti=secrets.token_hex(16), iat=now, exp=now + 60)
    data = (
        encode(b'{"alg":"HS256","typ":"JWT"}')
        + b"."
        + encode(json.dumps(claims).encode())
    )
    signature = hmac.digest(secret.encode(), data, hashlib.sha256)
    return (data + b"." + encode(signature)).decode()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--update-description", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
metadata = json.loads((root / "amo-metadata.json").read_text())
guide = (root / "chrome-classic-blue-faithful-description.md").read_text().strip()
# AMO strips embedded images. Keep the screenshots as clickable links.
description = metadata["description"]
description["en-US"] = description["en-US"].format(guide=guide.replace("![", "["))
output = root / "dist/amo-metadata.json"
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
print(output)

if args.update_description:
    manifest = json.loads((root / "theme/manifest.json").read_text())
    guid = manifest["browser_specific_settings"]["gecko"]["id"]
    path = "/api/v5/addons/addon/" + guid.replace("{", "%7B").replace("}", "%7D") + "/"
    connection = HTTPSConnection("addons.mozilla.org", timeout=30)
    connection.request(
        "PATCH",
        path,
        json.dumps({"description": description}),
        {
            "Authorization": "JWT " + token(),
            "Content-Type": "application/json",
        },
    )
    response = connection.getresponse()
    if response.status != 200:
        raise SystemExit(
            f"AMO returned {response.status}: {response.read().decode()[:500]}"
        )
    print("Updated description:", json.load(response)["url"])
