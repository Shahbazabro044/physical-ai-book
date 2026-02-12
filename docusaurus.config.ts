import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

const config: Config = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'AI-Native Learning Platform for the Future of Robotics',
  favicon: 'img/favicon.ico',

  future: {
    v4: true,
  },

  // GitHub Pages deployment config
  url: 'https://phusical-ai.github.io',
  baseUrl: '/phusical-ai/',
  organizationName: 'phusical-ai',
  projectName: 'phusical-ai',
  trailingSlash: false,

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  // Enable Mermaid diagrams
  markdown: {
    mermaid: true,
  },
  themes: ['@docusaurus/theme-mermaid'],

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          editUrl: 'https://github.com/phusical-ai/phusical-ai/tree/main/',
          showLastUpdateTime: true,
          showLastUpdateAuthor: true,
        },
        blog: {
          showReadingTime: true,
          feedOptions: {
            type: ['rss', 'atom'],
            xslt: true,
          },
          editUrl: 'https://github.com/phusical-ai/phusical-ai/tree/main/',
          onInlineTags: 'warn',
          onInlineAuthors: 'warn',
          onUntruncatedBlogPosts: 'warn',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
        sitemap: {
          lastmod: 'date',
          changefreq: 'weekly',
          priority: 0.5,
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    image: 'img/social-card.png',
    colorMode: {
      defaultMode: 'dark',
      disableSwitch: false,
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Physical AI',
      logo: {
        alt: 'Physical AI Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'tutorialSidebar',
          position: 'left',
          label: 'Course',
        },
        {
          type: 'dropdown',
          label: 'Modules',
          position: 'left',
          items: [
            {
              label: 'ROS 2 Fundamentals',
              to: '/docs/module-01-ros2/chapter-01-introduction',
            },
            {
              label: 'Gazebo & Unity Simulation',
              to: '/docs/module-02-simulation/chapter-01-introduction',
            },
            {
              label: 'NVIDIA Isaac',
              to: '/docs/module-03-isaac/chapter-01-introduction',
            },
            {
              label: 'VLA Models',
              to: '/docs/module-04-vla/chapter-01-introduction',
            },
          ],
        },
        {to: '/blog', label: 'Blog', position: 'left'},
        {
          href: 'https://github.com/phusical-ai/phusical-ai',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Learn',
          items: [
            {
              label: 'Getting Started',
              to: '/docs/intro',
            },
            {
              label: 'ROS 2',
              to: '/docs/module-01-ros2/chapter-01-introduction',
            },
            {
              label: 'Simulation',
              to: '/docs/module-02-simulation/chapter-01-introduction',
            },
          ],
        },
        {
          title: 'Advanced',
          items: [
            {
              label: 'NVIDIA Isaac',
              to: '/docs/module-03-isaac/chapter-01-introduction',
            },
            {
              label: 'VLA Models',
              to: '/docs/module-04-vla/chapter-01-introduction',
            },
          ],
        },
        {
          title: 'Community',
          items: [
            {
              label: 'GitHub',
              href: 'https://github.com/phusical-ai/phusical-ai',
            },
            {
              label: 'Discussions',
              href: 'https://github.com/phusical-ai/phusical-ai/discussions',
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Physical AI & Humanoid Robotics. Built with Docusaurus.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
      additionalLanguages: ['python', 'bash', 'yaml', 'json', 'cpp', 'csharp'],
    },
    // Algolia search can be configured later
    // algolia: { ... }
  } satisfies Preset.ThemeConfig,
};

export default config;
