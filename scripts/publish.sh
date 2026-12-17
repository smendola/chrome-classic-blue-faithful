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
if [ "${1:-}" = "--description-only" ]; then
  exec python3 scripts/listing.py --update-description
fi
if [ "$#" -ne 0 ]; then
  echo "Usage: scripts/publish.sh [--description-only]" >&2
  exit 2
fi
python3 scripts/listing.py
npx --yes web-ext@10.9.0 lint --source-dir=theme
npx --yes web-ext@10.9.0 sign --source-dir=theme \
  --channel=listed --amo-metadata=dist/amo-metadata.json --artifacts-dir=dist
if ! python3 scripts/listing.py --update-description; then
  echo "Release succeeded but the description update failed. Retry with ./scripts/publish.sh --description-only" >&2
  exit 1
fi
