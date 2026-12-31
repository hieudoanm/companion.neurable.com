#!/usr/bin/env bash
# Sync canonical branding into the landing package public directory.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BRANDING_SVG="$REPO_ROOT/assets/branding/svg"
LANDING_PUBLIC="$REPO_ROOT/packages/landing/public"

command -v rsvg-convert >/dev/null 2>&1 || {
  echo "rsvg-convert is required; install librsvg" >&2
  exit 1
}

mkdir -p "$LANDING_PUBLIC"

cp "$BRANDING_SVG/logo.svg" "$LANDING_PUBLIC/logo.svg"
cp "$BRANDING_SVG/favicon.svg" "$LANDING_PUBLIC/favicon.svg"
cp "$BRANDING_SVG/og.svg" "$LANDING_PUBLIC/og.svg"
rsvg-convert -w 192 -h 192 -o "$LANDING_PUBLIC/icon-192.png" "$BRANDING_SVG/square.svg"
rsvg-convert -w 512 -h 512 -o "$LANDING_PUBLIC/icon-512.png" "$BRANDING_SVG/square.svg"
rsvg-convert -w 180 -h 180 -o "$LANDING_PUBLIC/apple-touch-icon.png" "$BRANDING_SVG/square.svg"
rsvg-convert -w 1200 -h 630 -o "$LANDING_PUBLIC/og.png" "$BRANDING_SVG/og.svg"

if command -v magick >/dev/null 2>&1; then
  tmp="$(mktemp "${TMPDIR:-/tmp}/neurable-companion-favicon.XXXXXX.png")"
  trap 'rm -f "$tmp"' EXIT
  rsvg-convert -w 512 -h 512 -o "$tmp" "$BRANDING_SVG/favicon.svg"
  magick "$tmp" -define icon:auto-resize=16,32,48,64,256 "$LANDING_PUBLIC/favicon.ico"
else
  echo "note: 'magick' not found — favicon.ico not generated" >&2
fi

echo "synced branding assets into the landing package"
