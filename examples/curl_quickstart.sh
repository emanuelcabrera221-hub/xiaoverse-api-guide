#!/usr/bin/env bash
set -euo pipefail

: "${XIAOVERSE_API_KEY:?Please set XIAOVERSE_API_KEY (e.g. export XIAOVERSE_API_KEY=sk-your-api-key)}"
MODEL="${XIAOVERSE_MODEL:-gemini-3.5-flash-lite}"

curl -fsS https://www.xiaoverse.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${XIAOVERSE_API_KEY}" \
  -d "{
    \"model\": \"${MODEL}\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"你好，请用一句话介绍自己。\"}
    ],
    \"stream\": false
  }"
echo ""
