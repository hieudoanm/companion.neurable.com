# Asset notes

`assets/branding/svg/` contains the editable vector masters. Generated rasters
live in `assets/branding/png/` and package `public/` directories; do not edit
generated files directly.

## Conventions

- Keep the mark flat and geometric; use the existing dark tile, violet and
  teal palette.
- The mark is original to Neurable Companion: headphone band + EEG signal
  trace. Do not copy Neurable trademarks, logos, product photography, or brand
  assets.
- `logo.svg` is the canonical app mark; `favicon.svg`, `square.svg`, and
  `og.svg` are derived layouts.
- Run `assets/svg-to-png.sh` and `assets/sync-assets.sh` after changing a
  vector master.
