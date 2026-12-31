import type { FC } from 'react';

const GITHUB_URL = 'https://github.com/hieudoanm/companion.neurable.com';
const CORE_URL = `${GITHUB_URL}/tree/master/packages/libs/python/neurablecore`;
const RESEARCH_URL = `${GITHUB_URL}/tree/master/docs/product-research.md`;

const capabilities = [
  {
    code: '01',
    title: 'Quality-aware sessions',
    body: 'Live session state keeps contact, motion, clipping, flatline, and interference visible before any interpretation is shown.',
  },
  {
    code: '02',
    title: 'One-minute check-ins',
    body: 'A short resting-state capture produces alpha peak, band-power composition, quality gates, and a local baseline comparison.',
  },
  {
    code: '03',
    title: 'Focus session timeline',
    body: 'Work, study, creative, entertainment, and other sessions combine elapsed time, optional duration targets, notes, custom markers, experimental focus-style trends, and completion events.',
  },
  {
    code: '04',
    title: 'Research-shaped export',
    body: 'The core writes timestamped CSV samples, metrics, events, notes, check-ins, and session manifests that can be inspected, replayed, or reproduced without an account.',
  },
  {
    code: '05',
    title: 'Open interoperability',
    body: 'A narrow acquisition contract leaves room for Lab Streaming Layer, replay, future BLE adapters, notebooks, and external analysis tools.',
  },
  {
    code: '06',
    title: 'Local-first trust',
    body: 'No cloud account, telemetry, hidden synchronization, or data sale is required. Storage is explicit, exportable, and deletion-friendly.',
  },
] as const;

const metrics = [
  {
    name: 'Focus',
    body: 'A transparent beta/gamma-to-alpha/theta ratio scaled for experimentation. It is an attention-related heuristic, not a productivity score.',
  },
  {
    name: 'Load',
    body: 'A simple spectral effort heuristic kept beside its raw band-power inputs so the calculation can be audited and replaced.',
  },
  {
    name: 'Sleepiness',
    body: 'A delta/theta propensity heuristic with explicit closed-eye and relaxed-state confounds rather than false certainty.',
  },
  {
    name: 'Alpha peak frequency',
    body: 'The strongest rhythm in the 7–14 Hz range when signal quality is sufficient, useful as a cautious longitudinal marker.',
  },
] as const;

const pipeline = [
  {
    step: 'Acquire',
    title: '12 channels at 500 Hz',
    body: 'The development stream mirrors the public Research Kit shape while remaining hardware-neutral and deterministic.',
  },
  {
    step: 'Gate',
    title: 'Quality before inference',
    body: 'Flatline, high-amplitude, peak-to-peak, and transient-artifact rules decide whether a metric deserves to be displayed.',
  },
  {
    step: 'Process',
    title: 'Inspectable spectral features',
    body: 'Relative delta, theta, alpha, beta, and gamma power stay separate from downstream focus, load, and sleepiness heuristics.',
  },
  {
    step: 'Export',
    title: 'CSV, JSON, and open boundaries',
    body: 'Raw samples, metrics, provenance, and future LSL events remain portable instead of being locked inside a proprietary cloud.',
  },
] as const;

const architecture = [
  [
    'Acquisition boundary',
    'Synthetic, replay, LSL, or future BLE sources implement the same non-blocking read() contract.',
  ],
  [
    'Scientific core',
    'NumPy signal processing is pure Python, testable, and independent of rendering or transport code.',
  ],
  [
    'Hardware realism',
    'Design notes account for embedded C/C++, ARM-class processors, Bluetooth SoCs, biopotential ADCs, memory, power, and timing constraints.',
  ],
  [
    'Security posture',
    'Cloud/API additions must preserve IAM, least privilege, deletion rights, auditability, and privacy review rather than treating compliance as an afterthought.',
  ],
] as const;

const roadmap = [
  {
    phase: 'Now',
    title: 'Open foundation',
    body: 'Static product site, deterministic 12-channel 500 Hz simulator, PySide6 desktop workstation, CSV replay, session notes, archive review, personal baselines, 7/30/90-day local trends, session targets, heatmaps, quality gates, export, CLI, tests, and demo screenshots.',
  },
  {
    phase: 'Next',
    title: 'Companion interface',
    body: 'Harden interoperability with LSL fixtures, channel mapping, replay diagnostics, import previews, optional metric outlets, and notebook-friendly examples.',
  },
  {
    phase: 'Then',
    title: 'Interoperable research workflows',
    body: 'Evaluate documented hardware access only after protocol behavior, packet loss, clock drift, disconnects, charging state, and offline buffering can be tested honestly.',
  },
] as const;

const screenshotBase = `${GITHUB_URL}/blob/master/packages/apps/cross/qt/screenshots`;

const demoShots = [
  ['Live session', 'live-dark.png'],
  ['Analysis heatmaps', 'analysis-dark.png'],
  ['Artifact quality gate', 'quality-artifact-dark.png'],
  ['Archive review', 'review-checkin-dark.png'],
  ['CSV replay', 'live-replay-dark.png'],
  ['Settings and sources', 'settings-dark.png'],
  ['Compact layout', 'live-compact-dark.png'],
  ['Light theme', 'analysis-light.png'],
] as const;

const SignalVisual: FC = () => (
  <div className="device-visual" aria-label="Stylized headphone EEG session visualization">
    <div className="relative flex items-center gap-[7px] border-b border-white/10 px-[2px] pb-3.5 text-xs tracking-[0.08em] text-white/40 uppercase">
      <span className="bg-error h-[9px] w-[9px] rounded-full" />
      <span className="h-[9px] w-[9px] rounded-full bg-white/20" />
      <span className="h-[9px] w-[9px] rounded-full bg-white/20" />
      <strong className="ml-auto font-bold">live session</strong>
    </div>
    <div
      className="module-panel relative mx-auto my-5 grid grid-cols-8 gap-2.5 rounded-3xl border border-white/10 bg-black/20 p-4"
      aria-hidden="true"
    >
      {Array.from({ length: 24 }, (_, index) => (
        <i key={index} className={index % 9 === 0 ? 'warn' : index % 13 === 0 ? 'idle' : ''} />
      ))}
    </div>
    <div className="relative grid gap-2.5">
      {[
        ['focus', 'M0 34 C30 12 48 42 78 24 S128 8 158 30 S210 48 240 25 S296 10 320 28', '72'],
        ['load', 'M0 29 C28 35 45 13 73 20 S125 41 157 29 S202 8 236 24 S282 40 320 20', '48'],
        [
          'alpha peak',
          'M0 25 L20 19 L38 33 L57 14 L76 38 L96 21 L118 28 L140 15 L163 35 L188 23 L214 27 L238 11 L263 37 L289 18 L320 25',
          '10.2 Hz',
        ],
      ].map(([label, path, value]) => (
        <div
          className="trace-row grid grid-cols-[82px_1fr] items-center gap-3 rounded-2xl border border-white/10 bg-black/20 px-3 py-2"
          key={label}
        >
          <span className="text-[0.72rem] font-bold tracking-[0.07em] text-white/40 uppercase">
            {label} · {value}
          </span>
          <svg viewBox="0 0 320 48" role="img" aria-hidden="true" className="h-[42px] w-full">
            <path d={path} />
          </svg>
        </div>
      ))}
    </div>
    <div className="relative mt-3.5 grid grid-cols-3 gap-2.5">
      <span className="rounded-xl bg-white/5 p-2.5 text-xs text-white/50">
        <b className="block text-sm text-white/85">12</b> channels
      </span>
      <span className="rounded-xl bg-white/5 p-2.5 text-xs text-white/50">
        <b className="block text-sm text-white/85">500 Hz</b> sampling
      </span>
      <span className="rounded-xl bg-white/5 p-2.5 text-xs text-white/50">
        <b className="block text-sm text-white/85">local</b> export
      </span>
    </div>
  </div>
);

const HomePage: FC = () => (
  <main>
    <section className="relative overflow-hidden pt-24 pb-20">
      <div className="mx-auto grid w-[min(1120px,calc(100%-40px))] items-center gap-14 lg:grid-cols-[minmax(0,0.92fr)_minmax(380px,1.08fr)]">
        <div className="max-lg:mb-10">
          <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
            Open · local-first · quality-aware
          </p>
          <h1 className="mb-6 max-w-3xl text-[clamp(3.1rem,7vw,6.4rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            A transparent companion for headphone EEG.
          </h1>
          <p className="text-base-content/65 max-w-2xl text-lg">
            Neurable Companion is an independent open-source workstation inspired by the public
            Neurable One and Research Kit surface: 12-channel EEG, 500 Hz acquisition, check-ins,
            focus sessions, signal-quality gates, portable exports, and interoperable research
            workflows.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <a className="btn btn-primary rounded-full px-5 font-bold" href="#platform">
              Explore the platform
            </a>
            <a
              className="btn btn-neutral rounded-full px-5 font-bold"
              href={GITHUB_URL}
              target="_blank"
              rel="noreferrer"
            >
              View source
            </a>
          </div>
          <dl
            className="border-base-content/10 mt-10 grid max-w-md grid-cols-3 gap-4 border-t pt-5"
            aria-label="Project statistics"
          >
            <div>
              <dt className="text-2xl font-extrabold tracking-tight">12</dt>
              <dd className="text-base-content/45 m-0 text-sm">EEG channels</dd>
            </div>
            <div>
              <dt className="text-2xl font-extrabold tracking-tight">500 Hz</dt>
              <dd className="text-base-content/45 m-0 text-sm">target sampling</dd>
            </div>
            <div>
              <dt className="text-2xl font-extrabold tracking-tight">0</dt>
              <dd className="text-base-content/45 m-0 text-sm">cloud accounts</dd>
            </div>
          </dl>
        </div>
        <SignalVisual />
      </div>
    </section>

    <section className="border-error/25 bg-error/10 border-y py-4 text-sm">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <strong>Independent project.</strong> {independenceDisclaimer}
      </div>
    </section>

    <section id="platform" className="py-24">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
          Platform
        </p>
        <div className="mb-12 max-w-3xl">
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            The consumer loop and research loop share one honest core.
          </h2>
          <p>
            Public Neurable material describes check-ins, live focus sessions, audio feedback,
            longitudinal trends, raw research access, LSL streaming, and CSV recording. This project
            separates those product ideas into inspectable local components.
          </p>
        </div>
        <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          {capabilities.map((feature) => (
            <article
              className="border-base-content/10 from-base-content/8 to-base-content/3 rounded-3xl border bg-gradient-to-b p-6"
              key={feature.title}
            >
              <span className="bg-primary/15 text-primary mb-3 inline-flex rounded-full px-2.5 py-1 text-xs font-bold">
                {feature.code}
              </span>
              <h3 className="mb-2 text-lg font-bold">{feature.title}</h3>
              <p className="text-base-content/60 text-sm">{feature.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section id="metrics" className="bg-base-200/60 py-24">
      <div className="mx-auto grid w-[min(1120px,calc(100%-40px))] gap-14 lg:grid-cols-[minmax(0,0.95fr)_minmax(340px,1.05fr)]">
        <div>
          <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
            Metrics
          </p>
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            Experimental indices with the calculation left visible.
          </h2>
          <p className="text-base-content/65 max-w-2xl">
            Neurable Companion does not clone Brain Age, Brain Battery, Speed, or proprietary vendor
            scores. It starts with conservative spectral primitives and clearly labelled heuristics
            that can be suppressed when signal quality is weak.
          </p>
          <div className="mt-8 grid gap-5">
            {metrics.map((metric) => (
              <article
                key={metric.name}
                className="border-base-content/10 bg-base-content/4 rounded-2xl border p-4"
              >
                <h3 className="mb-1 font-bold">{metric.name}</h3>
                <p className="text-base-content/60 text-sm">{metric.body}</p>
              </article>
            ))}
          </div>
        </div>
        <aside className="border-base-content/10 from-base-content/8 to-base-content/3 rounded-3xl border bg-gradient-to-b p-7">
          <span className="bg-error/15 text-error mb-4 inline-flex rounded-full px-3 py-1 text-xs font-bold tracking-widest uppercase">
            quality gate
          </span>
          <h3>A dash is better than a confident artifact.</h3>
          <p>
            Movement, chewing, talking, hair under the sensors, loose fit, charging state,
            electrical interference, flatlines, and clipping can all invalidate a reading. Metrics
            below the quality threshold are hidden rather than presented as fact.
          </p>
          <ul className="text-base-content/70 mt-4 list-disc pl-5 text-sm">
            <li>flatline and disconnect detection</li>
            <li>high-amplitude transient rules</li>
            <li>peak-to-peak channel diagnostics</li>
            <li>minimum clean-window requirements</li>
          </ul>
        </aside>
      </div>
    </section>

    <section id="pipeline" className="py-24">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
          Pipeline
        </p>
        <div className="mb-12 max-w-3xl">
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            From acquisition boundary to portable evidence.
          </h2>
          <p>
            The implementation is shaped like a research tool first: small contracts, deterministic
            test data, pure signal processing, and explicit provenance.
          </p>
        </div>
        <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
          {pipeline.map((item) => (
            <article
              key={item.step}
              className="border-base-content/10 from-base-content/8 to-base-content/3 rounded-3xl border bg-gradient-to-b p-5"
            >
              <span className="bg-primary/15 text-primary mb-2 inline-flex rounded-full px-2.5 py-1 text-xs font-bold tracking-widest uppercase">
                {item.step}
              </span>
              <h3 className="mb-2 text-lg font-bold">{item.title}</h3>
              <p className="text-base-content/60 text-sm">{item.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section id="architecture" className="bg-base-200/60 py-24">
      <div className="mx-auto grid w-[min(1120px,calc(100%-40px))] gap-14 lg:grid-cols-[minmax(0,0.95fr)_minmax(340px,1.05fr)]">
        <div>
          <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
            Architecture
          </p>
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            Informed by the engineering constraints behind wearable neurotechnology.
          </h2>
          <p className="text-base-content/65 max-w-2xl">
            Public Neurable roles point to embedded C/C++, ARM microcontrollers, Bluetooth SoCs,
            biopotential ADCs, DSP pipelines, Python/Bash validation, cloud security, privacy, and
            compliance. The companion architecture keeps those constraints visible instead of hiding
            them behind a demo UI.
          </p>
          <div className="mt-8 grid gap-5">
            {architecture.map(([title, body]) => (
              <article
                key={title}
                className="border-base-content/10 bg-base-content/4 rounded-2xl border p-4"
              >
                <h3 className="mb-1 font-bold">{title}</h3>
                <p className="text-base-content/60 text-sm">{body}</p>
              </article>
            ))}
          </div>
        </div>
        <div
          className="border-base-content/10 self-start overflow-hidden rounded-3xl border bg-[#060809]"
          aria-label="Python core commands"
        >
          <div className="border-b border-white/10 px-4 py-3 text-xs font-bold tracking-widest text-white/40 uppercase">
            neurablecore
          </div>
          <pre>
            <code>{`cd packages/apps/cross/qt
uv sync --python 3.12 --group dev
uv run pytest
uv run ruff check .
QT_QPA_PLATFORM=offscreen \
  uv run python -m neurable_companion --smoke

cd ../../libs/python/neurablecore
uv sync --group dev
uv run pytest
uv run neurable-companion simulate \
  --seconds 10 \
  --output /tmp/neurable-session.csv`}</code>
          </pre>
          <a href={CORE_URL} target="_blank" rel="noreferrer">
            Inspect the scientific core
          </a>
        </div>
      </div>
    </section>

    <section className="py-24">
      <div className="mx-auto grid w-[min(1120px,calc(100%-40px))] gap-14 lg:grid-cols-[minmax(0,0.95fr)_minmax(340px,1.05fr)]">
        <div>
          <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
            Scientific guardrails
          </p>
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            Useful software signals, carefully bounded claims.
          </h2>
          <p className="text-base-content/65 max-w-2xl">
            EEG can reflect broad brain-state dynamics, but coarse spectral ratios are not a measure
            of thoughts, words, images, intelligence, clinical state, or productivity. This project
            treats uncertainty and missing data as first-class output.
          </p>
          <a
            className="text-primary mt-4 inline-block font-semibold hover:underline"
            href={RESEARCH_URL}
            target="_blank"
            rel="noreferrer"
          >
            Read the public-source research notes
          </a>
        </div>
        <ul className="m-0 grid list-none gap-4 self-center p-0">
          <li className="border-error/25 bg-error/8 rounded-xl border p-3.5 text-sm">
            No thought decoding, emotion recognition, or semantic inference claims.
          </li>
          <li className="border-error/25 bg-error/8 rounded-xl border p-3.5 text-sm">
            No medical, diagnostic, therapeutic, or cognitive-aging claims.
          </li>
          <li className="border-error/25 bg-error/8 rounded-xl border p-3.5 text-sm">
            No claim of parity with proprietary Neurable algorithms or consumer metrics.
          </li>
          <li className="border-error/25 bg-error/8 rounded-xl border p-3.5 text-sm">
            No hidden cloud synchronization, telemetry, or account dependency.
          </li>
          <li className="border-error/25 bg-error/8 rounded-xl border p-3.5 text-sm">
            No visualization that implies cortical source localization from headphone sensors.
          </li>
        </ul>
      </div>
    </section>

    <section id="demo" className="py-24">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
          Demo evidence
        </p>
        <div className="mb-12 max-w-3xl">
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            Every application state has deterministic screenshots.
          </h2>
          <p>
            The committed gallery covers Live, Analysis, Quality, Review, Settings, compact layouts,
            replay, artifact, event-rich, check-in, dark, and light states. Regenerate it from the
            Qt package rather than editing PNGs by hand.
          </p>
        </div>
        <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
          {demoShots.map(([label, file]) => (
            <a
              key={file}
              className="border-base-content/10 from-base-content/8 to-base-content/3 hover:border-primary/50 rounded-3xl border bg-gradient-to-b p-5 transition-colors"
              href={`${screenshotBase}/${file}`}
              target="_blank"
              rel="noreferrer"
            >
              <span className="bg-primary/15 text-primary mb-2 inline-flex rounded-full px-2.5 py-1 text-xs font-bold tracking-widest uppercase">
                PNG
              </span>
              <h3 className="mb-2 text-lg font-bold">{label}</h3>
              <p className="text-base-content/60 text-sm">Open generated demo screenshot</p>
            </a>
          ))}
        </div>
      </div>
    </section>

    <section id="roadmap" className="bg-base-200/60 py-24">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
          Roadmap
        </p>
        <div className="mb-12 max-w-3xl">
          <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
            Honest status, explicit next steps.
          </h2>
          <p>
            The repository contains a working foundation. Hardware support and stronger
            interpretation come only after validation against real acquisition behavior.
          </p>
        </div>
        <div className="grid gap-5 md:grid-cols-3">
          {roadmap.map((item) => (
            <article
              key={item.phase}
              className="border-base-content/10 from-base-content/8 to-base-content/3 rounded-3xl border bg-gradient-to-b p-6"
            >
              <span className="bg-primary/15 text-primary mb-2 inline-flex rounded-full px-2.5 py-1 text-xs font-bold tracking-widest uppercase">
                {item.phase}
              </span>
              <h3 className="mb-2 text-lg font-bold">{item.title}</h3>
              <p className="text-base-content/60 text-sm">{item.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section className="py-28 text-center">
      <div className="mx-auto w-[min(1120px,calc(100%-40px))]">
        <p className="text-primary mb-4 inline-flex items-center gap-2 text-xs font-extrabold tracking-[0.12em] uppercase before:h-[7px] before:w-[7px] before:rounded-full before:bg-current before:shadow-[0_0_20px_currentColor] before:content-['']">
          Build in public
        </p>
        <h2 className="mb-4 text-[clamp(2.1rem,4vw,3.7rem)] leading-[1.02] font-extrabold tracking-[-0.055em] text-balance">
          Open the signal. Own the data. Question the metric.
        </h2>
        <p>
          Start with the local scientific core, inspect the exports, and help shape a companion that
          treats trust as part of the product.
        </p>
        <div className="mt-8 flex flex-wrap gap-3">
          <a
            className="btn btn-primary rounded-full px-5 font-bold"
            href={CORE_URL}
            target="_blank"
            rel="noreferrer"
          >
            Explore neurablecore
          </a>
          <a
            className="btn btn-neutral rounded-full px-5 font-bold"
            href={GITHUB_URL}
            target="_blank"
            rel="noreferrer"
          >
            Follow the repository
          </a>
        </div>
      </div>
    </section>
  </main>
);

const independenceDisclaimer =
  'Neurable Companion is not affiliated with or endorsed by Neurable. It does not use proprietary Neurable algorithms, and its experimental metrics are not vendor-validated, medical, diagnostic, or thought-decoding measurements.';

export default HomePage;
