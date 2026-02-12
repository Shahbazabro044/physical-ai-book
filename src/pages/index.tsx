import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import ModuleCard from '@site/src/components/ModuleCard';

import styles from './index.module.css';

interface Module {
  title: string;
  description: string;
  icon: string;
  link: string;
  estimatedHours: number;
}

const modules: Module[] = [
  {
    title: 'ROS 2 Fundamentals',
    description: 'Master the Robot Operating System 2 - the industry standard for building complex robotic systems with distributed communication.',
    icon: '🤖',
    link: '/docs/module-01-ros2/chapter-01-introduction',
    estimatedHours: 20,
  },
  {
    title: 'Gazebo & Unity Simulation',
    description: 'Create digital twins and virtual environments to test your robots safely before deploying to real hardware.',
    icon: '🎮',
    link: '/docs/module-02-simulation/chapter-01-introduction',
    estimatedHours: 15,
  },
  {
    title: 'NVIDIA Isaac',
    description: 'Harness GPU-accelerated AI for perception, navigation, and manipulation with NVIDIA\'s powerful robotics platform.',
    icon: '🧠',
    link: '/docs/module-03-isaac/chapter-01-introduction',
    estimatedHours: 25,
  },
  {
    title: 'Vision-Language-Action',
    description: 'Implement cutting-edge multimodal AI models that can see, understand instructions, and act in the physical world.',
    icon: '👁️',
    link: '/docs/module-04-vla/chapter-01-introduction',
    estimatedHours: 30,
  },
];

interface Feature {
  title: string;
  description: string;
  icon: string;
}

const features: Feature[] = [
  {
    title: 'AI-Native Learning',
    description: 'Ask questions and get instant answers from our RAG-powered chatbot that understands the course content.',
    icon: '💬',
  },
  {
    title: 'Personalized Content',
    description: 'Adjust difficulty levels and get content tailored to your skill level and learning goals.',
    icon: '🎯',
  },
  {
    title: 'Urdu Translation',
    description: 'Read course content in Urdu for better understanding and accessibility.',
    icon: '🌐',
  },
  {
    title: 'Progress Tracking',
    description: 'Track your learning journey with chapter completion, bookmarks, and personalized recommendations.',
    icon: '📊',
  },
  {
    title: 'Hands-On Projects',
    description: 'Apply your knowledge with practical projects in simulation and real hardware.',
    icon: '🔧',
  },
  {
    title: 'Open Source',
    description: 'Built with open-source tools. Contribute, customize, and make it your own.',
    icon: '🔓',
  },
];

function HomepageHeader(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className={styles.heroTitle}>
          {siteConfig.title}
        </Heading>
        <p className={styles.heroSubtitle}>{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--primary button--lg"
            to="/docs/intro">
            Start Learning
          </Link>
          <Link
            className="button button--secondary button--lg"
            to="/docs/module-01-ros2/chapter-01-introduction">
            Jump to ROS 2
          </Link>
        </div>
      </div>
    </header>
  );
}

function ModulesSection(): ReactNode {
  return (
    <section className={styles.modules}>
      <div className="container">
        <Heading as="h2" className={styles.sectionTitle}>
          Course Modules
        </Heading>
        <p className={styles.sectionSubtitle}>
          Four comprehensive modules covering the complete stack of modern robotics
        </p>
        <div className={styles.modulesGrid}>
          {modules.map((module, idx) => (
            <ModuleCard key={idx} {...module} />
          ))}
        </div>
      </div>
    </section>
  );
}

function FeaturesSection(): ReactNode {
  return (
    <section className={styles.features}>
      <div className="container">
        <Heading as="h2" className={styles.sectionTitle}>
          AI-Native Learning Experience
        </Heading>
        <p className={styles.sectionSubtitle}>
          More than just documentation - an intelligent learning platform
        </p>
        <div className={styles.featuresGrid}>
          {features.map((feature, idx) => (
            <div key={idx} className={styles.featureCard}>
              <div className={styles.featureIcon}>{feature.icon}</div>
              <h3 className={styles.featureTitle}>{feature.title}</h3>
              <p className={styles.featureDescription}>{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

function CTASection(): ReactNode {
  return (
    <section className={styles.cta}>
      <div className="container">
        <Heading as="h2" className={styles.ctaTitle}>
          Ready to Build the Future of Robotics?
        </Heading>
        <p className={styles.ctaSubtitle}>
          Join thousands of learners mastering Physical AI and Humanoid Robotics
        </p>
        <div className={styles.ctaButtons}>
          <Link
            className="button button--primary button--lg"
            to="/docs/intro">
            Get Started Free
          </Link>
          <Link
            className="button button--outline button--lg"
            href="https://github.com/phusical-ai/phusical-ai">
            View on GitHub
          </Link>
        </div>
      </div>
    </section>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title="Learn Physical AI & Humanoid Robotics"
      description="AI-Native Educational Platform for mastering ROS 2, Gazebo, NVIDIA Isaac, and Vision-Language-Action models">
      <HomepageHeader />
      <main>
        <ModulesSection />
        <FeaturesSection />
        <CTASection />
      </main>
    </Layout>
  );
}
