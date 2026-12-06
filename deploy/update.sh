#!/bin/sh
# Update this install to the newest signed image. Refuses to run anything whose cosign signature does not come from
# the repo's release workflow on main. Usage (on the server, in the install folder): sudo sh deploy/update.sh [tag]
# One-time: install cosign, and `docker login ghcr.io` with a token that can only read packages.
set -eu
IMAGE=ghcr.io/hetav-spam/vaqard
TAG=${1:-main}
IDENTITY='^https://github\.com/[Hh]etav-spam/(vaqard|kavach)/\.github/workflows/release\.yml@refs/heads/main$'
ISSUER=https://token.actions.githubusercontent.com

out=$(cosign verify "$IMAGE:$TAG" --certificate-identity-regexp "$IDENTITY" --certificate-oidc-issuer "$ISSUER")
digest=$(printf '%s' "$out" | grep -o '"docker-manifest-digest":"sha256:[0-9a-f]*"' | head -1 | cut -d'"' -f4)
[ -n "$digest" ] || { echo "no verified digest: refusing to update" >&2; exit 1; }
pinned="$IMAGE@$digest"
echo "signature verified: $pinned"

docker pull "$pinned"
touch .env
grep -v -E '^(VAQARD|KAVACH)_IMAGE=' .env > .env.new || true
echo "VAQARD_IMAGE=$pinned" >> .env.new
mv .env.new .env && chmod 600 .env
docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml -f deploy/docker-compose.image.yml up -d --no-build --remove-orphans
echo "running $pinned"
