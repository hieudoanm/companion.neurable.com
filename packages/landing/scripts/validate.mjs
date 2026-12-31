import fs from 'node:fs';

const requiredFiles = [
  'src/app/page.tsx',
  'src/app/layout.tsx',
  'src/app/globals.css',
  'public/logo.svg',
  'public/favicon.svg',
  'public/og.svg',
  'public/robots.txt',
  'public/llms.txt',
];

for (const file of requiredFiles) {
  if (!fs.existsSync(file)) {
    throw new Error(`Missing required landing file: ${file}`);
  }
}

const page = fs.readFileSync('src/app/page.tsx', 'utf8');
const layout = fs.readFileSync('src/app/layout.tsx', 'utf8');
const config = fs.readFileSync('next.config.ts', 'utf8');
const combined = `${page}\n${layout}`;

const requiredPhrases = [
  'Neurable Companion',
  '12-channel',
  '500 Hz',
  'not affiliated with or endorsed by Neurable',
  'not vendor-validated',
  'packages/libs/python/neurablecore',
  'packages/apps/cross/qt',
  'live-replay-dark.png',
  'review-checkin-dark.png',
];

for (const phrase of requiredPhrases) {
  if (!combined.includes(phrase)) {
    throw new Error(`Landing content is missing required phrase: ${phrase}`);
  }
}

if (/emotiv|kernel companion/i.test(combined)) {
  throw new Error('Landing content contains a copied project reference');
}

if (!config.includes("output: 'export'")) {
  throw new Error('Next.js static export is not configured');
}

if (!config.includes('/companion.neurable.com')) {
  throw new Error('GitHub Pages base path is not configured');
}

console.log('landing validation passed');
