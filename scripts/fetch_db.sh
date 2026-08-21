#!/usr/bin/env bash
# Fetch Indo Gaul datasets from HuggingFace into the skill's references/ dir.
# Run when you want to refresh the slang lexicon / conversation samples.
# Usage: bash scripts/fetch_db.sh
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/references"
mkdir -p "$DIR"
echo "=> Saving to $DIR"

echo "=> Fetching LorthGyu/indonesian-slang-lexicon (train.jsonl)"
curl -sL --max-time 60 "https://huggingface.co/datasets/LorthGyu/indonesian-slang-lexicon/resolve/main/data/train.jsonl" -o "$DIR/slang_lexicon.jsonl"

echo "=> Fetching MMumtazSakho/bahasa-gaul-indo (gaul_alpaca.json)"
curl -sL --max-time 60 "https://huggingface.co/datasets/MMumtazSakho/bahasa-gaul-indo/resolve/main/gaul_alpaca.json" -o "$DIR/gaul_conversations.json"

echo "=> Verifying..."
wc -l "$DIR/slang_lexicon.jsonl"
python3 -c "import json;d=json.load(open('$DIR/gaul_conversations.json'));print('gaul entries:',len(d))" 2>/dev/null || echo "gaul_conversations.json present"
echo "Done."
