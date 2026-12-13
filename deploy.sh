#!/usr/bin/env bash
# Build the site and put it on Cloudflare. (A quick way back to GitHub Pages: delete the two custom domains in Cloudflare, add the
# DNS records GitHub asks for, and push main. The files are the same.)
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
python3 tools/build.py
exec "${ROSTY_MAC_REPO:-$HOME/Developer/Rostyslav}/relay/node_modules/.bin/wrangler" deploy
