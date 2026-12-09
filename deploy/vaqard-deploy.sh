#!/bin/sh
# Auto-deploy entry point. Installed once on the server as /usr/local/bin/vaqard-deploy and bound to the CI deploy key
# in ~ubuntu/.ssh/authorized_keys with `restrict,command="sudo /usr/local/bin/vaqard-deploy"`, so that key can do
# exactly one thing: update /opt/kavach to the latest main and rebuild. It takes no input from the caller.
set -eu
exec 9>/var/lock/vaqard-deploy.lock
flock -n 9 || { echo "another deploy is running" >&2; exit 75; }
cd /opt/kavach
git pull --ff-only
F=$(cat .compose-files 2>/dev/null || echo "-f docker-compose.yml -f deploy/docker-compose.prod.yml")
# shellcheck disable=SC2086 # $F is a list of -f flags
docker compose $F up -d --build --remove-orphans
docker image prune -f >/dev/null
# shellcheck disable=SC2086
docker compose $F ps
echo "deployed $(git rev-parse --short HEAD)"
