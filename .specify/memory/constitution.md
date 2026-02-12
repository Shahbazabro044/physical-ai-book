<!--
Sync Impact Report:
Version change: Initial → 1.0.0
Added sections:
  - Core Principles (7 principles)
  - Technical Standards
  - Development Workflow
  - Governance
Modified principles: N/A (initial creation)
Templates requiring updates:
  ✅ plan-template.md (aligned with constitution principles)
  ✅ spec-template.md (aligned with user story requirements)
  ✅ tasks-template.md (aligned with modular development approach)
Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Constitution

## Core Principles

### I. Modular Content Architecture

Each content module (ROS 2, Gazebo/Unity, NVIDIA Isaac, Vision-Language-Action) MUST be:
- Independently readable and comprehensible
- Self-contained with clear learning objectives
- Interlinked with cross-references to related concepts
- Structured with progressive complexity (beginner → intermediate → advanced)

**Rationale**: Educational content requires clear mental models. Modular architecture enables learners to navigate based on their background and goals while maintaining coherent learning paths.

### II. Documentation-First Development

Every feature MUST have documentation written BEFORE implementation:
- User-facing documentation in `/docs` hierarchy
- Component documentation for UI elements
- API documentation for any backend integrations
- Configuration documentation for deployment

**Rationale**: Documentation-first ensures clarity of intent, enables parallel work, and guarantees maintainability. Users should never encounter undocumented features.

### III. Accessibility & Internationalization

All content and UI elements MUST support:
- Dark/Light mode theming
- Responsive design (mobile, tablet, desktop)
- Semantic HTML and ARIA labels for screen readers
- Internationalization (i18n) framework with Urdu translation support
- Clear typography and contrast ratios meeting WCAG 2.1 AA

**Rationale**: Technical education should be accessible to diverse learners regardless of visual preferences, devices, or language backgrounds.

### IV. Progressive Enhancement

Features MUST be implemented in layers:
- Core content functionality first (static Docusaurus site)
- Enhancement features second (personalization, translation)
- Advanced AI features third (RAG chatbot, recommendations)

Each layer MUST work independently; failure of advanced features MUST NOT break core functionality.

**Rationale**: Ensures reliable user experience and allows incremental delivery. Core learning content remains accessible even when advanced features are unavailable.

### V. Component-Based UI Architecture

All UI components MUST be:
- Reusable React components in `/src/components`
- Independently testable with clear props interfaces
- Documented with usage examples
- Styled with Docusaurus theming system (no hardcoded colors)

Avoid: Large monolithic page components, inline styles, prop drilling beyond 2 levels.

**Rationale**: Component-based architecture enables consistency, maintainability, and rapid iteration. Theming system ensures visual coherence across the site.

### VI. Future-Ready Backend Integration

All backend integrations (RAG chatbot, authentication, personalization) MUST:
- Be designed with placeholder interfaces first
- Use environment variables for configuration
- Implement graceful degradation when services unavailable
- Follow REST or GraphQL conventions for API contracts
- Include error boundaries and user-friendly error messages

**Rationale**: Enables frontend development to proceed independently while backend services are under development. Clear contracts prevent integration issues.

### VII. GitHub Pages Deployment Pipeline

Deployment configuration MUST:
- Build static assets via GitHub Actions
- Support custom domain configuration
- Include build optimization (minification, code splitting)
- Generate sitemap and robots.txt
- Preserve URLs across deployments (no broken links)

**Rationale**: Automated deployment ensures consistency and enables rapid iteration. Static site generation provides excellent performance and SEO.

## Technical Standards

### Technology Stack

**Frontend Framework**: Docusaurus 3.x (latest stable)
**Language**: JavaScript/TypeScript (TypeScript preferred for components)
**Styling**: Docusaurus Infima CSS framework + custom CSS modules
**Deployment**: GitHub Pages via GitHub Actions
**Version Control**: Git with conventional commits

### Content Structure

```text
docs/
├── intro.md                          # Book introduction
├── module-01-ros2/                   # ROS 2 Robotic Nervous System
│   ├── chapter-01-introduction.md
│   ├── chapter-02-nodes.md
│   └── ...
├── module-02-simulation/             # Gazebo & Unity Digital Twin
│   ├── chapter-01-introduction.md
│   └── ...
├── module-03-isaac/                  # NVIDIA Isaac AI Robot Brain
│   ├── chapter-01-introduction.md
│   └── ...
└── module-04-vla/                    # Vision-Language-Action Robotics
    ├── chapter-01-introduction.md
    └── ...
```

### UI Component Requirements

All interactive elements MUST:
- Provide visual feedback (hover, active, focus states)
- Include loading states for async operations
- Display error states with actionable messages
- Support keyboard navigation

### Performance Standards

- **Initial Load**: < 3 seconds on 3G connection
- **Time to Interactive**: < 5 seconds
- **Lighthouse Score**: > 90 for Performance, Accessibility, Best Practices, SEO
- **Bundle Size**: Main bundle < 300KB (gzipped)

### Security Requirements

- No hardcoded credentials or API keys
- Use environment variables for all configuration
- Implement Content Security Policy headers
- Sanitize user input for any interactive features
- HTTPS only for all external API calls

## Development Workflow

### Feature Development Process

1. **Specification**: Create feature spec in `/specs/<feature-name>/spec.md`
2. **Planning**: Generate architectural plan via `/sp.plan`
3. **Task Breakdown**: Generate tasks via `/sp.tasks`
4. **Implementation**: Follow TDD for components with user interaction
5. **Documentation**: Update relevant docs pages
6. **Review**: Self-review checklist before commit
7. **Integration**: Merge to main branch, deploy to preview

### Branching Strategy

- `main`: Production-ready code, deployed to GitHub Pages
- `feature/<name>`: Feature branches for new content or functionality
- `fix/<name>`: Bug fix branches

### Testing Requirements

**Unit Tests** (for interactive components):
- React component tests using Jest and React Testing Library
- Test user interactions and state changes
- Test error boundaries

**Integration Tests** (for multi-component features):
- Test user flows (e.g., personalization workflow)
- Test API integration with mocked services

**Manual Testing** (for content):
- Verify all content renders correctly
- Check cross-references and internal links
- Test on mobile, tablet, desktop viewports
- Verify dark/light mode rendering

### Documentation Standards

All documentation MUST follow:
- Markdown format with Docusaurus-specific frontmatter
- Clear headings hierarchy (H1 → H2 → H3)
- Code blocks with language identifiers
- Admonitions for tips, warnings, notes
- Internal links using relative paths
- External links with descriptive text

## Governance

### Constitution Authority

This constitution supersedes all other development practices. When conflicts arise between this constitution and other guidance, the constitution takes precedence.

### Amendment Process

Constitution amendments require:
1. Documented justification for the change
2. Impact analysis on existing code and documentation
3. Migration plan if breaking existing conventions
4. Version bump following semantic versioning:
   - **MAJOR**: Backward-incompatible principle changes
   - **MINOR**: New principles or materially expanded guidance
   - **PATCH**: Clarifications, wording, non-semantic refinements

### Compliance Verification

All pull requests and code reviews MUST verify:
- Adherence to modular content architecture
- Documentation completeness
- Accessibility standards compliance
- Component reusability and proper theming
- No hardcoded secrets or configuration

### Complexity Justification

Any violation of these principles MUST be explicitly justified in the implementation plan with:
- Why the violation is necessary
- What simpler alternative was considered
- Why the simpler alternative was insufficient

### Architectural Decision Records (ADRs)

Significant architectural decisions MUST be documented as ADRs in `history/adr/` including:
- Context and problem statement
- Decision made and rationale
- Alternatives considered and why rejected
- Consequences and tradeoffs

**Version**: 1.0.0 | **Ratified**: 2026-02-09 | **Last Amended**: 2026-02-09
