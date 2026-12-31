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
    body: 'Work, study, creative, and custom sessions combine elapsed time, annotations, experimental focus-style trends, and completion events.',
  },
  {
    code: '04',
    title: 'Research-shaped export',
    body: 'The core writes timestamped CSV samples, JSON metrics, and session manifests that can be inspected or reproduced without an account.',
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
  ['Acquisition boundary', 'Synthetic, replay, LSL, or future BLE sources implement the same non-blocking read() contract.'],
  ['Scientific core', 'NumPy signal processing is pure Python, testable, and independent of rendering or transport code.'],
  ['Hardware realism', 'Design notes account for embedded C/C++, ARM-class processors, Bluetooth SoCs, biopotential ADCs, memory, power, and timing constraints.'],
  ['Security posture', 'Cloud/API additions must preserve IAM, least privilege, deletion rights, auditability, and privacy review rather than treating compliance as an afterthought.'],
] as const;

const roadmap = [
  {
    phase: 'Now',
    title: 'Open foundation',
    body: 'Static product site, deterministic 12-channel 500 Hz simulator, PySide6 desktop workstation, quality gates, spectral metrics, CSV/JSON export, CLI, tests, and screenshot validation.',
  },
  {
    phase: 'Next',
    title: 'Companion interface',
    body: 'Deepen the desktop companion with richer check-in review, session notes, replay fixtures, longitudinal stores, and hardware-adapter documentation.',
  },
  {
    phase: 'Then',
    title: 'Interoperable research workflows',
    body: 'LSL input/output validation, replay fixtures, notebook examples, personal baselines, longitudinal stores, and hardware-adapter documentation.',
  },
] as const;

const SignalVisual: FC = () => (
  <div className="device-visual" aria-label="Stylized headphone EEG session visualization">
    <div className="device-toolbar">
      <span />
      <span />
      <span />
      <strong>live session</strong>
    </div>
    <div className="module-panel" aria-hidden="true">
      {Array.from({ length: 24 }, (_, index) => (
        <i key={index} className={index % 9 === 0 ? 'warn' : index % 13 === 0 ? 'idle' : ''} />
      ))}
    </div>
    <div className="trace-stack">
      {[
        ['focus', 'M0 34 C30 12 48 42 78 24 S128 8 158 30 S210 48 240 25 S296 10 320 28', '72'],
        ['load', 'M0 29 C28 35 45 13 73 20 S125 41 157 29 S202 8 236 24 S282 40 320 20', '48'],
        ['alpha peak', 'M0 25 L20 19 L38 33 L57 14 L76 38 L96 21 L118 28 L140 15 L163 35 L188 23 L214 27 L238 11 L263 37 L289 18 L320 25', '10.2 Hz'],
      ].map(([label, path, value]) => (
        <div className="trace-row" key={label}>
          <span>{label} · {value}</span>
          <svg viewBox="0 0 320 48" role="img" aria-hidden="true">
            <path d={path} />
          </svg>
        </div>
      ))}
    </div>
    <div className="visual-metrics">
      <span><b>12</b> channels</span>
      <span><b>500 Hz</b> sampling</span>
      <span><b>local</b> export</span>
    </div>
  </div>
);

const HomePage: FC = () => (
  <main>
    <section className="hero">
      <div className="container hero-grid">
        <div className="hero-copy">
          <p className="eyebrow">Open · local-first · quality-aware</p>
          <h1>A transparent companion for headphone EEG.</h1>
          <p className="hero-lede">
            Neurable Companion is an independent open-source workstation inspired by
            the public Neurable One and Research Kit surface: 12-channel EEG,
            500 Hz acquisition, check-ins, focus sessions, signal-quality gates,
            portable exports, and interoperable research workflows.
          </p>
          <div className="hero-actions">
            <a className="button primary" href="#platform">
              Explore the platform
            </a>
            <a className="button secondary" href={GITHUB_URL} target="_blank" rel="noreferrer">
              View source
            </a>
          </div>
          <dl className="hero-stats" aria-label="Project statistics">
            <div><dt>12</dt><dd>EEG channels</dd></div>
            <div><dt>500 Hz</dt><dd>target sampling</dd></div>
            <div><dt>0</dt><dd>cloud accounts</dd></div>
          </dl>
        </div>
        <SignalVisual />
      </div>
    </section>

    <section className="disclaimer-strip">
      <div className="container">
        <strong>Independent project.</strong> Neurable Companion is not affiliated with or endorsed by Neurable.
        It does not use proprietary Neurable algorithms, and its experimental metrics are not vendor-validated,
        medical, diagnostic, or thought-decoding measurements.
      </div>
    </section>

    <section id="platform" className="section">
      <div className="container">
        <p className="eyebrow">Platform</p>
        <div className="section-heading">
          <h2>The consumer loop and research loop share one honest core.</h2>
          <p>
            Public Neurable material describes check-ins, live focus sessions, audio feedback,
            longitudinal trends, raw research access, LSL streaming, and CSV recording. This project
            separates those product ideas into inspectable local components.
          </p>
        </div>
        <div className="card-grid">
          {capabilities.map((feature) => (
            <article className="feature-card" key={feature.title}>
              <span>{feature.code}</span>
              <h3>{feature.title}</h3>
              <p>{feature.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section id="metrics" className="section section-alt">
      <div className="container split">
        <div>
          <p className="eyebrow">Metrics</p>
          <h2>Experimental indices with the calculation left visible.</h2>
          <p className="section-copy">
            Neurable Companion does not clone Brain Age, Brain Battery, Speed, or proprietary
            vendor scores. It starts with conservative spectral primitives and clearly labelled
            heuristics that can be suppressed when signal quality is weak.
          </p>
          <div className="metric-list">
            {metrics.map((metric) => (
              <article key={metric.name}>
                <h3>{metric.name}</h3>
                <p>{metric.body}</p>
              </article>
            ))}
          </div>
        </div>
        <aside className="quality-card">
          <span className="card-kicker">quality gate</span>
          <h3>A dash is better than a confident artifact.</h3>
          <p>
            Movement, chewing, talking, hair under the sensors, loose fit, charging state,
            electrical interference, flatlines, and clipping can all invalidate a reading.
            Metrics below the quality threshold are hidden rather than presented as fact.
          </p>
          <ul>
            <li>flatline and disconnect detection</li>
            <li>high-amplitude transient rules</li>
            <li>peak-to-peak channel diagnostics</li>
            <li>minimum clean-window requirements</li>
          </ul>
        </aside>
      </div>
    </section>

    <section id="pipeline" className="section">
      <div className="container">
        <p className="eyebrow">Pipeline</p>
        <div className="section-heading">
          <h2>From acquisition boundary to portable evidence.</h2>
          <p>
            The implementation is shaped like a research tool first: small contracts,
            deterministic test data, pure signal processing, and explicit provenance.
          </p>
        </div>
        <div className="pipeline-grid">
          {pipeline.map((item) => (
            <article key={item.step}>
              <span>{item.step}</span>
              <h3>{item.title}</h3>
              <p>{item.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section id="architecture" className="section section-alt">
      <div className="container split">
        <div>
          <p className="eyebrow">Architecture</p>
          <h2>Informed by the engineering constraints behind wearable neurotechnology.</h2>
          <p className="section-copy">
            Public Neurable roles point to embedded C/C++, ARM microcontrollers, Bluetooth SoCs,
            biopotential ADCs, DSP pipelines, Python/Bash validation, cloud security, privacy,
            and compliance. The companion architecture keeps those constraints visible instead
            of hiding them behind a demo UI.
          </p>
          <div className="architecture-list">
            {architecture.map(([title, body]) => (
              <article key={title}>
                <h3>{title}</h3>
                <p>{body}</p>
              </article>
            ))}
          </div>
        </div>
        <div className="terminal-card" aria-label="Python core commands">
          <div className="terminal-title">neurablecore</div>
          <pre><code>{`cd packages/apps/cross/qt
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
  --output /tmp/neurable-session.csv`}</code></pre>
          <a href={CORE_URL} target="_blank" rel="noreferrer">Inspect the scientific core</a>
        </div>
      </div>
    </section>

    <section className="section">
      <div className="container split science-split">
        <div>
          <p className="eyebrow">Scientific guardrails</p>
          <h2>Useful software signals, carefully bounded claims.</h2>
          <p className="section-copy">
            EEG can reflect broad brain-state dynamics, but coarse spectral ratios are not a
            measure of thoughts, words, images, intelligence, clinical state, or productivity.
            This project treats uncertainty and missing data as first-class output.
          </p>
          <a className="text-link" href={RESEARCH_URL} target="_blank" rel="noreferrer">
            Read the public-source research notes
          </a>
        </div>
        <ul className="guardrail-list">
          <li>No thought decoding, emotion recognition, or semantic inference claims.</li>
          <li>No medical, diagnostic, therapeutic, or cognitive-aging claims.</li>
          <li>No claim of parity with proprietary Neurable algorithms or consumer metrics.</li>
          <li>No hidden cloud synchronization, telemetry, or account dependency.</li>
          <li>No visualization that implies cortical source localization from headphone sensors.</li>
        </ul>
      </div>
    </section>

    <section id="roadmap" className="section section-alt">
      <div className="container">
        <p className="eyebrow">Roadmap</p>
        <div className="section-heading">
          <h2>Honest status, explicit next steps.</h2>
          <p>
            The repository contains a working foundation. Hardware support and stronger
            interpretation come only after validation against real acquisition behavior.
          </p>
        </div>
        <div className="roadmap-grid">
          {roadmap.map((item) => (
            <article key={item.phase}>
              <span>{item.phase}</span>
              <h3>{item.title}</h3>
              <p>{item.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>

    <section className="final-cta">
      <div className="container">
        <p className="eyebrow">Build in public</p>
        <h2>Open the signal. Own the data. Question the metric.</h2>
        <p>
          Start with the local scientific core, inspect the exports, and help shape a
          companion that treats trust as part of the product.
        </p>
        <div className="hero-actions">
          <a className="button primary" href={CORE_URL} target="_blank" rel="noreferrer">
            Explore neurablecore
          </a>
          <a className="button secondary" href={GITHUB_URL} target="_blank" rel="noreferrer">
            Follow the repository
          </a>
        </div>
      </div>
    </section>
  </main>
);

export default HomePage;
