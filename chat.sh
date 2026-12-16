#!/usr/bin/env bash
# Requires Bash and curl 7.76+. Prints the full JSON response.
set -eu
: "${TOKANA_KEY:?Set TOKANA_KEY first}"
: "${TOKANA_MODEL:?Set TOKANA_MODEL first}"
if [[ ! "$TOKANA_MODEL" =~ ^[a-zA-Z0-9._:/-]+$ || "$TOKANA_KEY" =~ [[:space:]] ]]; then
  echo "Check the model ID and key format." >&2
  exit 1
fi
printf 'Authorization: Bearer %s\n' "$TOKANA_KEY" |
  curl -q --silent --show-error --fail-with-body --max-time 60 \
    --header @- --header "Content-Type: application/json" \
    --data '{"model":"'"$TOKANA_MODEL"'","messages":[{"role":"user","content":"در یک جمله بگو توکن چیست."}],"max_tokens":128}' \
    https://tokana.ir/v1/chat/completions
