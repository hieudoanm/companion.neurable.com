import type { FC } from 'react';

const GITHUB_URL = 'https://github.com/hieudoanm/companion.neurable.com';

const Footer: FC = () => (
  <footer className="site-footer">
    <div className="container footer-grid">
      <div>
        <strong>Neurable Companion</strong>
        <p>
          Independent open-source software for inspectable EEG acquisition,
          quality control, metrics, and portable local exports.
        </p>
      </div>
      <nav aria-label="Footer navigation">
        <a href={GITHUB_URL} target="_blank" rel="noreferrer">
          Source
        </a>
        <a
          href={`${GITHUB_URL}/tree/master/packages/libs/python/neurablecore`}
          target="_blank"
          rel="noreferrer">
          Python core
        </a>
        <a href={`${GITHUB_URL}/tree/master/docs`} target="_blank" rel="noreferrer">
          Research notes
        </a>
      </nav>
    </div>
  </footer>
);

export default Footer;
