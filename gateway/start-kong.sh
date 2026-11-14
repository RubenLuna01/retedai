#!/bin/sh
set -eu

KONG_DECLARATIVE_CONFIG=$(mktemp /tmp/retedai-kong.XXXXXX)
export KONG_DECLARATIVE_CONFIG
awk -f /opt/retedai/render-routes.awk /opt/retedai/kong.yml > "$KONG_DECLARATIVE_CONFIG"

exec /docker-entrypoint.sh "$@"
