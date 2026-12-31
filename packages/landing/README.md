# Neurable Companion Landing

Static marketing and documentation site for Neurable Companion — the
independent, open-source, local-first EEG companion and research workstation.
Next.js 16 App Router static export deployed to GitHub Pages at
`https://hieudoanm.github.io/companion.neurable.com/`.

## Commands

```bash
pnpm install
pnpm dev          # dev server
pnpm build        # static export -> out/  (prebuild cleans .next/ and out/)
pnpm lint         # eslint
pnpm typecheck    # tsc --noEmit
pnpm test         # scripts/validate.mjs — required-file and content checks
```

## Structure

- `src/app/layout.tsx` — root layout, metadata, fonts, global `Navbar`/`Footer`
- `src/app/page.tsx` — landing content: product direction, capability table,
  scientific-limits disclosure
- `src/app/globals.css` — design tokens and styles
- `src/components/` — `Navbar`, `Footer`
- `scripts/validate.mjs` — test gate: verifies required files and content
  survive refactors
- `public/` — brand assets plus crawler/metadata files (`robots.txt`,
  `llms.txt`, `og.svg`)

## Conventions

- `output: 'export'` must stay — no API routes, server actions, or runtime
  backend. `basePath`/`assetPrefix` are `/companion.neurable.com` in
  production only.
- Copy must keep the independence and scientific-limits disclaimers: not
  affiliated with or endorsed by Neurable, no medical, diagnostic,
  productivity, emotion-recognition, or thought-decoding claims.
- Formatting is repo-root prettier (`pnpm format` from the repository root);
  do not hand-format around it.

See `AGENTS.md` for agent-facing rules and the root `README.md` for the
product overview.
