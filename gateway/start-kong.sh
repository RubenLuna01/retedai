#!/bin/sh
set -eu

config_dir=$(mktemp -d /tmp/retedai-kong.XXXXXX)
KONG_DECLARATIVE_CONFIG="$config_dir/kong.yml"
export KONG_DECLARATIVE_CONFIG
awk -f /opt/retedai/render-routes.awk /opt/retedai/kong.yml > "$KONG_DECLARATIVE_CONFIG"

exec /docker-entrypoint.sh "$@"
