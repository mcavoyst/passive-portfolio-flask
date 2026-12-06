#!/bin/sh
# Pull new commits and rebuild the container if anything changed. Run from cron.
set -e
cd "$(dirname "$0")/.."
git fetch -q
[ "$(git rev-parse HEAD)" = "$(git rev-parse '@{u}')" ] && exit 0
git pull -q --ff-only
docker compose up -d --build
echo "$(date -Is) deployed $(git rev-parse --short HEAD)"
