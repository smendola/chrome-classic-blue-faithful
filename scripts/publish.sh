#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if [ -f .env ]; then
  set -a
  . ./.env
  set +a
fi
: "${WEB_EXT_API_KEY:?Set the Mozilla Add-ons JWT issuer}"
: "${WEB_EXT_API_SECRET:?Set the Mozilla Add-ons JWT secret}"
npx --yes web-ext@10.9.0 lint --source-dir=theme
exec npx --yes web-ext@10.9.0 sign --source-dir=theme \
  --channel=listed --amo-metadata=amo-metadata.json --artifacts-dir=dist
