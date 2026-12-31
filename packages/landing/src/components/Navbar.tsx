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
  <header className="border-base-content/10 bg-base-100/80 sticky top-0 z-20 border-b backdrop-blur-lg">
    <div className="mx-auto flex h-16 w-[min(1120px,calc(100%-40px))] items-center gap-7">
      <a
        href={`${basePath}/`}
        className="inline-flex items-center gap-2.5 text-base font-bold tracking-tight"
        aria-label="Neurable Companion home"
      >
        <Image src={`${basePath}/logo.svg`} alt="" width={34} height={34} />
        <span>Neurable Companion</span>
      </a>
      <nav className="ml-auto flex items-center gap-1" aria-label="Primary navigation">
        {links.map(([label, href]) => (
          <a
            key={href}
            href={href}
            className="text-base-content/60 hover:bg-base-content/5 hover:text-base-content rounded-full px-3 py-2 text-sm font-semibold transition"
          >
            {label}
          </a>
        ))}
      </nav>
      <a
        className="btn btn-sm btn-outline rounded-full"
        href={GITHUB_URL}
        target="_blank"
        rel="noreferrer"
      >
        GitHub
      </a>
    </div>
  </header>
);

export default Navbar;
