import type { FC } from 'react';

const GITHUB_URL = 'https://github.com/hieudoanm/companion.neurable.com';

const Footer: FC = () => (
  <footer className="bg-black/10 py-8">
    <div className="mx-auto flex w-[min(1120px,calc(100%-40px))] flex-wrap items-start justify-between gap-8">
      <div className="max-w-md">
        <strong>Neurable Companion</strong>
        <p className="text-base-content/55 mt-2 text-sm">
          Independent open-source software for inspectable EEG acquisition, quality control,
          metrics, and portable local exports.
        </p>
      </div>
      <nav aria-label="Footer navigation" className="flex gap-5 text-sm font-semibold">
        <a href={GITHUB_URL} target="_blank" rel="noreferrer" className="hover:text-primary">
          Source
        </a>
        <a
          href={`${GITHUB_URL}/tree/master/packages/libs/python/neurablecore`}
          target="_blank"
          rel="noreferrer"
          className="hover:text-primary"
        >
          Python core
        </a>
        <a
          href={`${GITHUB_URL}/tree/master/docs`}
          target="_blank"
          rel="noreferrer"
          className="hover:text-primary"
        >
          Research notes
        </a>
      </nav>
    </div>
  </footer>
);

export default Footer;
