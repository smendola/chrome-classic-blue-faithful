#!/bin/sh
set -eu
: "${WEB_EXT_API_KEY:?Set the Mozilla Add-ons JWT issuer}"
: "${WEB_EXT_API_SECRET:?Set the Mozilla Add-ons JWT secret}"
cd "$(dirname "$0")/.."
npx --yes web-ext@10.9.0 lint --source-dir=theme
exec npx --yes web-ext@10.9.0 sign --source-dir=theme \
  --channel=listed --amo-metadata=amo-metadata.json --artifacts-dir=dist
