#!/usr/bin/env bash
# Product Hunt API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Product Hunt API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh trending
#   bash examples/curl.sh profile "<product url>"                             # trending 结果里的 url / the url from a trending result
#   bash examples/curl.sh comments "<product url>"                            # trending 结果里的 url / the url from a trending result
#   bash examples/curl.sh reviews https://www.producthunt.com/products/claude
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <trending|profile|comments|reviews> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a product url" >&2; exit 2; }; }

case "$action" in
  trending)                     params="{}" ;;
  profile | comments | reviews) need; params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use trending, profile, comments or reviews)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"producthunt\",\"action\":\"$action\",\"params\":$params}"
echo
