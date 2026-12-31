import type { Metadata } from 'next';
import type { FC, ReactNode } from 'react';
import Footer from '@/components/Footer';
import Navbar from '@/components/Navbar';
import './globals.css';

const SITE_URL = 'https://hieudoanm.github.io/companion.neurable.com/';

const JSON_LD = {
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': 'WebSite',
      name: 'Neurable Companion',
      url: 'https://hieudoanm.github.io/companion.neurable.com/',
      description:
        'Neurable Companion is an independent open-source local-first EEG companion and research workstation inspired by public Neurable One and Research Kit capabilities.',
    },
    {
      '@type': 'SoftwareApplication',
      name: 'Neurable Companion',
      applicationCategory: 'DeveloperApplication',
      operatingSystem: 'Any',
      description:
        'Neurable Companion is an independent open-source local-first EEG companion and research workstation inspired by public Neurable One and Research Kit capabilities.',
      url: 'https://hieudoanm.github.io/companion.neurable.com/',
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
    },
  ],
};

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: 'Neurable Companion — Local-first 12-channel EEG workstation',
  description:
    'Neurable Companion is an independent open-source local-first EEG companion and research workstation inspired by public Neurable One and Research Kit capabilities.',
  keywords: [
    'Neurable',
    'EEG',
    'brain computer interface',
    'neurotechnology',
    'Lab Streaming Layer',
    'Python',
    'local-first',
  ],
  openGraph: {
    siteName: 'Neurable Companion',
    type: 'website',
    title: 'Neurable Companion — Local-first 12-channel EEG workstation',
    description:
      'Independent open software for quality-aware EEG sessions, transparent experimental metrics, portable exports, and future LSL/BLE interoperability.',
    url: SITE_URL,
    images: ['/og.svg'],
  },
  twitter: { card: 'summary_large_image', images: ['/og.svg'] },
};

interface RootLayoutProps {
  children: ReactNode;
}

const RootLayout: FC<RootLayoutProps> = ({ children }) => (
  <html lang="en" className="scroll-smooth" data-theme="neurable-dark">
    <body>
      <Navbar />
      {children}
      <Footer />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(JSON_LD) }}
      />
    </body>
  </html>
);

export default RootLayout;
