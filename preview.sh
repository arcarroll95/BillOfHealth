#!/usr/bin/env bash
# Build the site exactly like the deploy workflow does, then serve it at http://localhost:8000
set -euo pipefail
cd "$(dirname "$0")"
rm -rf _site && mkdir -p _site
cp -r site/. _site/ && cp -r registry data _site/
python3 -m http.server 8000 -d _site
