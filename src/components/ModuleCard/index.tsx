import type {ReactNode} from 'react';
import Link from '@docusaurus/Link';
import styles from './ModuleCard.module.css';

export interface ModuleCardProps {
  title: string;
  description: string;
  icon: string;
  link: string;
  estimatedHours: number;
}

export default function ModuleCard({
  title,
  description,
  icon,
  link,
  estimatedHours,
}: ModuleCardProps): ReactNode {
  return (
    <Link to={link} className={styles.card}>
      <div className={styles.icon}>{icon}</div>
      <h3 className={styles.title}>{title}</h3>
      <p className={styles.description}>{description}</p>
      <div className={styles.meta}>
        <span className={styles.hours}>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="16"
            height="16"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <circle cx="12" cy="12" r="10" />
            <polyline points="12 6 12 12 16 14" />
          </svg>
          {estimatedHours} hours
        </span>
        <span className={styles.cta}>
          Start Learning
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="16"
            height="16"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <line x1="5" y1="12" x2="19" y2="12" />
            <polyline points="12 5 19 12 12 19" />
          </svg>
        </span>
      </div>
    </Link>
  );
}
