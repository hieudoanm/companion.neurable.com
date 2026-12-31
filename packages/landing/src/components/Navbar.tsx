import Image from 'next/image';
import type { FC } from 'react';

const GITHUB_URL = 'https://github.com/hieudoanm/companion.neurable.com';

const links = [
  ['Platform', '#platform'],
  ['Metrics', '#metrics'],
  ['Architecture', '#architecture'],
  ['Roadmap', '#roadmap'],
] as const;

const basePath = process.env.NODE_ENV === 'production' ? '/companion.neurable.com' : '';

const Navbar: FC = () => (
  <header className="site-header">
    <div className="nav-shell">
      <a href={`${basePath}/`} className="brand" aria-label="Neurable Companion home">
        <Image src={`${basePath}/logo.svg`} alt="" width={34} height={34} />
        <span>Neurable Companion</span>
      </a>
      <nav className="nav-links" aria-label="Primary navigation">
        {links.map(([label, href]) => (
          <a key={href} href={href}>
            {label}
          </a>
        ))}
      </nav>
      <a className="nav-github" href={GITHUB_URL} target="_blank" rel="noreferrer">
        GitHub
      </a>
    </div>
  </header>
);

export default Navbar;
