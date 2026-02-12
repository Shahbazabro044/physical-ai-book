---
description: "Task list for Physical AI & Humanoid Robotics AI-Native Textbook Platform implementation"
---

# Tasks: Physical AI & Humanoid Robotics Platform

**Input**: Design documents from `/specs/master/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Strategy**: Frontend-First Development with Progressive Enhancement

**Organization**: Tasks grouped by phase to enable independent MVP delivery and iterative enhancement

## Format: `[ID] [P?] [Phase] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Phase]**: US1 (User Story 1), US2, etc., or SETUP, BACKEND, AUTH
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: Repository root for Docusaurus, `backend/` for FastAPI
- All paths shown are from repository root

---

## Phase 0: Project Initialization (SETUP)

**Purpose**: Initialize Docusaurus project and establish foundation

- [ ] T001 [SETUP] Install Node.js 18+ and verify installation with `node --version`
- [ ] T002 [SETUP] Initialize Docusaurus TypeScript project: `npx create-docusaurus@latest . classic --typescript`
- [ ] T003 [SETUP] Install additional dependencies: `npm install @docusaurus/theme-mermaid clsx`
- [ ] T004 [P] [SETUP] Create `.gitignore` with Node.js, TypeScript, Docusaurus patterns
- [ ] T005 [P] [SETUP] Create `.env.local.example` template with API endpoint placeholders
- [ ] T006 [SETUP] Configure Git repository: `git init && git add . && git commit -m "chore: initialize Docusaurus project"`

---

## Phase 1: Core Documentation Structure (User Story 1 - P1) 🎯 MVP

**Goal**: Enable users to browse course content with proper navigation

**Independent Test**: User navigates homepage → module → chapter with formatting

### Module Structure Setup

- [ ] T007 [P] [US1] Create module directory `docs/module-01-ros2/` with `_category_.json`:
  ```json
  {
    "label": "ROS 2 Robotic Nervous System",
    "position": 1,
    "link": {
      "type": "generated-index",
      "description": "Master the Robot Operating System 2 for distributed robot control"
    }
  }
  ```
- [ ] T008 [P] [US1] Create module directory `docs/module-02-simulation/` with `_category_.json`:
  ```json
  {
    "label": "Gazebo & Unity Digital Twin",
    "position": 2,
    "link": {
      "type": "generated-index",
      "description": "Learn simulation environments for virtual robot testing"
    }
  }
  ```
- [ ] T009 [P] [US1] Create module directory `docs/module-03-isaac/` with `_category_.json`:
  ```json
  {
    "label": "NVIDIA Isaac AI Robot Brain",
    "position": 3,
    "link": {
      "type": "generated-index",
      "description": "Harness NVIDIA Isaac for AI-powered robotics"
    }
  }
  ```
- [ ] T010 [P] [US1] Create module directory `docs/module-04-vla/` with `_category_.json`:
  ```json
  {
    "label": "Vision-Language-Action Robotics",
    "position": 4,
    "link": {
      "type": "generated-index",
      "description": "Implement multimodal AI for embodied intelligence"
    }
  }
  ```

### Sample Chapter Content

- [ ] T011 [US1] Create `docs/intro.md` course introduction with frontmatter:
  ```markdown
  ---
  sidebar_position: 0
  title: Welcome to Physical AI
  ---
  ```
- [ ] T012 [P] [US1] Create `docs/module-01-ros2/chapter-01-introduction.md` with sample content (estimated_time: 45, difficulty: beginner)
- [ ] T013 [P] [US1] Create `docs/module-02-simulation/chapter-01-introduction.md` with sample content
- [ ] T014 [P] [US1] Create `docs/module-03-isaac/chapter-01-introduction.md` with sample content
- [ ] T015 [P] [US1] Create `docs/module-04-vla/chapter-01-introduction.md` with sample content

### Configuration

- [ ] T016 [US1] Configure `docusaurus.config.ts` with:
  - Site metadata (title: "Physical AI & Humanoid Robotics")
  - Theme config (dark/light mode, navbar, footer)
  - Plugins (sitemap, SEO)
  - Preset classic configuration
- [ ] T017 [US1] Configure `sidebars.ts` for automatic sidebar generation
- [ ] T018 [US1] Add custom CSS variables in `src/css/custom.css` (primary colors, fonts, spacing)

**Checkpoint**: Run `npm start` and verify:
- Homepage loads
- 4 modules visible in sidebar
- Sample chapters render with markdown formatting
- Dark/light mode toggle works

---

## Phase 2: Homepage & Navigation (User Story 1 - P1 continued)

**Goal**: Create engaging homepage with module cards and navigation

### Homepage Development

- [ ] T019 [US1] Create `src/pages/index.tsx` with:
  - Hero section (title, subtitle, CTA button)
  - Module cards grid (4 cards with icons, titles, descriptions)
  - Features section (AI-native learning, hands-on projects, etc.)
  - TypeScript interfaces for props
- [ ] T020 [US1] Create `src/components/ModuleCard/index.tsx` component:
  - Props: `{ title, description, icon, link, estimatedHours }`
  - Hover effects, responsive design
  - CSS Module: `ModuleCard.module.css`
- [ ] T021 [US1] Create `src/components/ModuleCard/ModuleCard.module.css` with card styling
- [ ] T022 [US1] Update `src/css/custom.css` with homepage-specific styles (hero, grid layout)

### Navbar Configuration

- [ ] T023 [US1] Update `docusaurus.config.ts` navbar with:
  - Logo
  - Modules dropdown (links to all 4 modules)
  - GitHub link
  - Dark/light mode toggle
- [ ] T024 [US1] Add logo files to `static/img/logo.svg` (placeholder or AI-generated)

**Checkpoint**: Verify homepage displays module cards, navbar dropdown works, theme toggle persists

---

## Phase 3: Chapter Action Buttons (User Story 2 - P2)

**Goal**: Add interactive action buttons to chapters (Personalize, Translate, Ask AI)

### Component Development

- [ ] T025 [US2] Create `src/components/ActionButtons/index.tsx` with:
  - Three button components (PersonalizeButton, TranslateButton, AskAIButton)
  - Click handlers (console.log for now)
  - TypeScript interfaces: `ActionButtonsProps`
- [ ] T026 [US2] Create `src/components/ActionButtons/ActionButtons.module.css` with:
  - Button group layout (horizontal row)
  - Individual button styles (icons, hover effects)
  - Responsive design (stack vertically on mobile)
- [ ] T027 [US2] Create `src/components/ActionButtons/types.ts` with TypeScript types
- [ ] T028 [US2] Create `src/components/PersonalizeModal/index.tsx` with:
  - Modal component (skill level, learning goals form)
  - Form state management (React useState)
  - Submit handler (localStorage for Phase 1)
  - Close button and backdrop click
- [ ] T029 [US2] Create `src/components/PersonalizeModal/PersonalizeModal.module.css`

### Theme Customization (Swizzling)

- [ ] T030 [US2] Swizzle DocItem component: `npm run swizzle @docusaurus/theme-classic DocItem/Layout -- --wrap`
- [ ] T031 [US2] Edit `src/theme/DocItem/Layout/index.tsx` to inject ActionButtons above chapter content:
  ```tsx
  import ActionButtons from '@site/src/components/ActionButtons';
  // ... inject <ActionButtons /> before {children}
  ```

### Mock Services

- [ ] T032 [P] [US2] Create `src/services/mockData.ts` with:
  ```typescript
  export const mockChatResponse = (query: string) => ({
    response: "This is a placeholder. Backend in Phase 2.",
    modelUsed: "mock",
    timestamp: new Date().toISOString(),
  });
  export const mockTranslation = (text: string) => ({
    translatedText: "[Urdu translation coming soon]",
    cached: false,
  });
  ```

**Checkpoint**: Verify action buttons visible on chapter pages, PersonalizeModal opens/closes, mock responses work

---

## Phase 4: Floating Chatbot UI (User Story 3 - P3)

**Goal**: Add persistent chatbot widget accessible from all pages

### Chatbot Component

- [ ] T033 [US3] Create `src/components/ChatWidget/index.tsx` with:
  - Floating button (bottom-right, fixed position)
  - Expandable chat panel (slide up animation)
  - Message list area (scrollable)
  - Input field with send button
  - State: `isOpen`, `messages[]`
- [ ] T034 [US3] Create `src/components/ChatWidget/ChatWidget.module.css` with:
  - Floating button styles (circle, icon, z-index high)
  - Chat panel styles (width, height, shadow, border-radius)
  - Message bubbles (user vs assistant styling)
  - Input field and send button
- [ ] T035 [US3] Create `src/components/ChatWidget/ChatMessage.tsx` for individual messages:
  - Props: `{ role, content, timestamp }`
  - Different styles for user/assistant messages
- [ ] T036 [US3] Create `src/components/ChatWidget/types.ts` with TypeScript interfaces

### Global Integration

- [ ] T037 [US3] Swizzle Root component: `npm run swizzle @docusaurus/theme-classic Root -- --wrap`
- [ ] T038 [US3] Edit `src/theme/Root.tsx` to mount ChatWidget globally:
  ```tsx
  import ChatWidget from '@site/src/components/ChatWidget';
  export default function Root({children}) {
    return (
      <>
        {children}
        <ChatWidget />
      </>
    );
  }
  ```

### Mock Chat Service

- [ ] T039 [US3] Create `src/services/chatService.ts` with:
  - `sendMessage(query: string, context?: string): Promise<ChatResponse>`
  - Uses `mockChatResponse` from mockData.ts
  - Simulates 1-second delay with `setTimeout`
  - Returns structured response with chapter references

**Checkpoint**: Verify floating button visible, chat panel opens/closes, mock messages display correctly

---

## Phase 5: Responsive Design & Optimization (User Story 1 - P1 Polish)

**Goal**: Ensure mobile responsiveness and performance optimization

### Responsive CSS

- [ ] T040 [P] [US1] Add mobile breakpoints to `src/css/custom.css`:
  - @media (max-width: 768px) - tablet
  - @media (max-width: 480px) - mobile
  - Adjust font sizes, spacing, grid columns
- [ ] T041 [P] [US1] Update `ModuleCard.module.css` for mobile (single column grid)
- [ ] T042 [P] [US1] Update `ActionButtons.module.css` for mobile (vertical stack)
- [ ] T043 [P] [US1] Update `ChatWidget.module.css` for mobile (full-width panel)

### Performance Optimization

- [ ] T044 [US1] Configure `docusaurus.config.ts` plugins for:
  - Sitemap generation (`@docusaurus/plugin-sitemap`)
  - SEO metadata
  - Image optimization (lazy loading)
- [ ] T045 [US1] Add `static/robots.txt` with:
  ```
  User-agent: *
  Allow: /
  Sitemap: https://phusical-ai.github.io/sitemap.xml
  ```
- [ ] T046 [US1] Optimize bundle size:
  - Run `npm run build` and check bundle analyzer
  - Lazy load heavy components if needed
  - Ensure main bundle < 300KB gzipped

**Checkpoint**: Test on mobile devices (320px width), run Lighthouse audit (target >90 all categories)

---

## Phase 6: GitHub Pages Deployment (User Story 1 - P1 Deployment)

**Goal**: Automate deployment to GitHub Pages

### Deployment Configuration

- [ ] T047 [US1] Create `.github/workflows/deploy.yml` with:
  ```yaml
  name: Deploy to GitHub Pages
  on:
    push:
      branches: [main]
  jobs:
    deploy:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        - uses: actions/setup-node@v3
          with:
            node-version: 18
        - run: npm ci
        - run: npm run build
        - uses: peaceiris/actions-gh-pages@v3
          with:
            github_token: ${{ secrets.GITHUB_TOKEN }}
            publish_dir: ./build
  ```
- [ ] T048 [US1] Update `docusaurus.config.ts` with:
  - `url: 'https://<username>.github.io'`
  - `baseUrl: '/phusical-ai/'` (or custom domain)
  - `organizationName: '<your-org>'`
  - `projectName: 'phusical-ai'`
- [ ] T049 [US1] (Optional) Add `static/CNAME` for custom domain
- [ ] T050 [US1] Test build locally: `npm run build && npm run serve`
- [ ] T051 [US1] Push to GitHub and verify GitHub Actions workflow triggers
- [ ] T052 [US1] Enable GitHub Pages in repository settings (gh-pages branch)

**Checkpoint**: Verify site deploys successfully and is accessible at GitHub Pages URL

---

## Phase 7: Backend Foundation (Phase 2 - Backend Setup)

**Goal**: Initialize FastAPI backend with database connections

### Backend Project Setup

- [ ] T053 [BACKEND] Create `backend/` directory structure:
  ```
  backend/
  ├── src/
  │   ├── __init__.py
  │   ├── main.py
  │   ├── api/
  │   ├── services/
  │   ├── models/
  │   └── db/
  ├── tests/
  ├── requirements.txt
  └── .env.example
  ```
- [ ] T054 [BACKEND] Create `backend/requirements.txt` with dependencies:
  ```
  fastapi==0.109.0
  uvicorn[standard]==0.27.0
  llama-index==0.10.0
  llama-index-vector-stores-qdrant==0.2.0
  qdrant-client==1.7.0
  openai==1.12.0
  sqlalchemy==2.0.25
  psycopg2-binary==2.9.9
  python-dotenv==1.0.0
  mangum==0.17.0
  ```
- [ ] T055 [BACKEND] Create `backend/.env.example`:
  ```
  OPENAI_API_KEY=sk-...
  QDRANT_URL=https://your-cluster.qdrant.io
  QDRANT_API_KEY=your-key
  DATABASE_URL=postgresql://user:pass@host:5432/dbname
  ```
- [ ] T056 [BACKEND] Create Python virtual environment: `python -m venv venv`
- [ ] T057 [BACKEND] Install dependencies: `pip install -r requirements.txt`

### FastAPI Application

- [ ] T058 [BACKEND] Create `backend/src/main.py` with basic FastAPI app:
  ```python
  from fastapi import FastAPI
  from fastapi.middleware.cors import CORSMiddleware

  app = FastAPI(title="Physical AI Platform API")

  app.add_middleware(
      CORSMiddleware,
      allow_origins=["*"],  # Update for production
      allow_credentials=True,
      allow_methods=["*"],
      allow_headers=["*"],
  )

  @app.get("/api/v1/health")
  def health_check():
      return {"status": "healthy"}
  ```
- [ ] T059 [BACKEND] Test server locally: `uvicorn src.main:app --reload --port 8000`

### Database Setup

- [ ] T060 [BACKEND] Create `backend/src/db/postgres.py` with SQLAlchemy engine:
  ```python
  from sqlalchemy import create_engine
  from sqlalchemy.pool import NullPool
  import os

  DATABASE_URL = os.getenv("DATABASE_URL")
  engine = create_engine(DATABASE_URL, poolclass=NullPool)
  ```
- [ ] T061 [BACKEND] Create `backend/src/db/qdrant.py` with Qdrant client:
  ```python
  from qdrant_client import QdrantClient
  import os

  client = QdrantClient(
      url=os.getenv("QDRANT_URL"),
      api_key=os.getenv("QDRANT_API_KEY"),
  )
  ```
- [ ] T062 [BACKEND] Create SQLAlchemy models in `backend/src/models/`:
  - `user.py` (User model)
  - `chat_message.py` (ChatMessage model)
  - `user_progress.py` (UserProgress model)
  - (See data-model.md for schema)

**Checkpoint**: Backend server runs, health check endpoint responds, database connections initialized

---

## Phase 8: RAG Pipeline Implementation (Phase 2 - AI Integration)

**Goal**: Implement LlamaIndex RAG for context-aware chatbot

### Embeddings Generation

- [ ] T063 [BACKEND] Create `backend/scripts/generate_embeddings.py`:
  - Read all markdown files from `../docs/`
  - Chunk content (512 tokens, 50 token overlap)
  - Generate embeddings with `text-embedding-3-small`
  - Store in Qdrant with metadata (chapter_id, module_id, heading)
- [ ] T064 [BACKEND] Create Qdrant collection with 1536 dimensions (cosine distance)
- [ ] T065 [BACKEND] Run embedding script: `python scripts/generate_embeddings.py`

### RAG Service

- [ ] T066 [BACKEND] Create `backend/src/services/rag_pipeline.py`:
  - Initialize LlamaIndex VectorStoreIndex with Qdrant
  - Create query engine with GPT-4-turbo
  - Implement query routing (GPT-4 vs GPT-3.5 based on complexity)
  - Return response with chapter references
- [ ] T067 [BACKEND] Create `backend/src/services/embeddings.py` with embedding utility functions

### Chat API Endpoints

- [ ] T068 [BACKEND] Create `backend/src/api/routes/chat.py`:
  - `POST /api/v1/chat/message` - Send query, receive AI response
  - `GET /api/v1/chat/history/{sessionId}` - Retrieve chat history
  - `POST /api/v1/chat/session` - Create new session
  - (See contracts/chat-api.yaml for full spec)
- [ ] T069 [BACKEND] Implement chat message storage in Postgres
- [ ] T070 [BACKEND] Add rate limiting middleware (10 queries/hour per session)

### Translation API

- [ ] T071 [P] [BACKEND] Create `backend/src/api/routes/translation.py`:
  - `POST /api/v1/translate/text` - Translate snippet to Urdu
  - Use OpenAI GPT-4-turbo for translation
  - (See contracts/translation-api.yaml)

**Checkpoint**: RAG chatbot responds to queries with relevant chapter context, translation API works

---

## Phase 9: Frontend-Backend Integration (Phase 2 continued)

**Goal**: Connect frontend components to real backend APIs

### API Client Setup

- [ ] T072 [US3] Create `src/services/api.ts` base API client:
  ```typescript
  const API_BASE_URL = process.env.VITE_API_URL || 'http://localhost:8000';

  export async function apiCall<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
    if (!response.ok) throw new Error(`API Error: ${response.statusText}`);
    return response.json();
  }
  ```
- [ ] T073 [US3] Update `src/services/chatService.ts` to call real API:
  - Replace mockChatResponse with `apiCall('/api/v1/chat/message', ...)`
  - Handle errors with try-catch
  - Add loading states
- [ ] T074 [P] [US2] Update `src/services/translationService.ts` to call real API

### Component Updates

- [ ] T075 [US3] Update `ChatWidget/index.tsx`:
  - Add error boundary
  - Display loading spinner during API calls
  - Show chapter references in responses
  - Store session ID in localStorage
- [ ] T076 [US2] Update `ActionButtons/index.tsx`:
  - Connect TranslateButton to translation API
  - Add error messages for API failures
  - Graceful degradation if backend unavailable

### Environment Variables

- [ ] T077 [US3] Create `.env.local` in frontend:
  ```
  VITE_API_URL=http://localhost:8000
  ```
- [ ] T078 [US3] Update `.env.local.example` with API URL template

**Checkpoint**: Frontend successfully calls backend APIs, displays real AI responses, handles errors gracefully

---

## Phase 10: Authentication (Phase 3 - User Accounts)

**Goal**: Implement user authentication with better-auth

### Backend Auth Setup

- [ ] T079 [AUTH] Install better-auth backend: `pip install better-auth-python`
- [ ] T080 [AUTH] Create `backend/src/api/routes/auth.py`:
  - Configure better-auth with Google/GitHub OAuth
  - `GET /api/v1/auth/session` - Get current session
  - `POST /api/v1/auth/logout` - Logout user
  - (See contracts/auth-api.yaml)
- [ ] T081 [AUTH] Add session middleware to verify JWT tokens
- [ ] T082 [AUTH] Create user management endpoints in `backend/src/api/routes/user.py`:
  - `GET /api/v1/user/profile`
  - `PATCH /api/v1/user/profile`
  - `POST /api/v1/user/onboarding`
  - `GET /api/v1/user/preferences`
  - `PUT /api/v1/user/preferences`
  - `GET /api/v1/user/progress`
  - `POST /api/v1/user/progress`

### Frontend Auth Integration

- [ ] T083 [AUTH] Install better-auth client: `npm install better-auth`
- [ ] T084 [AUTH] Create `src/lib/auth.ts`:
  ```typescript
  import { createAuthClient } from "better-auth/client";

  export const authClient = createAuthClient({
    baseURL: process.env.VITE_API_URL,
    socialProviders: ["google", "github"],
  });
  ```
- [ ] T085 [AUTH] Create `src/components/AuthModal/index.tsx`:
  - Sign in/sign up form
  - OAuth buttons (Google, GitHub)
  - Loading states
- [ ] T086 [AUTH] Update navbar in `docusaurus.config.ts` to show user profile when logged in

### Onboarding Flow

- [ ] T087 [AUTH] Create `src/components/OnboardingModal/index.tsx`:
  - Multi-step form (skill level, learning goals, preferred language)
  - Submit to `/api/v1/user/onboarding`
  - Show on first login only
- [ ] T088 [AUTH] Create `src/components/OnboardingModal/OnboardingModal.module.css`

### User Dashboard

- [ ] T089 [AUTH] Create `src/pages/dashboard.tsx`:
  - Display user progress (completion percentage)
  - Show bookmarked chapters
  - "Continue Learning" button (last-read chapter)
  - Module completion cards

**Checkpoint**: Users can sign in with Google/GitHub, complete onboarding, see personalized dashboard

---

## Phase 11: Progress Tracking & Personalization (Phase 3 continued)

**Goal**: Track user progress and personalize content

### Progress Tracking

- [ ] T090 [AUTH] Create `src/hooks/useProgress.ts` custom React hook:
  - Track chapter views (send to `/api/v1/user/progress`)
  - Update progress percentage based on scroll position
  - Mark chapters as completed
- [ ] T091 [AUTH] Add progress indicator to chapter pages (progress bar at top)
- [ ] T092 [AUTH] Create `src/components/BookmarkButton/index.tsx`:
  - Toggle bookmark state
  - Call `/api/v1/user/progress` API
  - Show bookmark icon in sidebar

### Personalization Engine

- [ ] T093 [BACKEND] Create `backend/src/services/personalization.py`:
  - Recommend chapters based on skill level
  - Filter content by user goals
  - Sort by difficulty matching user progress
- [ ] T094 [BACKEND] Add personalization endpoint to user routes
- [ ] T095 [US2] Update PersonalizeModal to save preferences to backend

**Checkpoint**: User progress tracked per chapter, bookmarks persist, personalized recommendations shown

---

## Phase 12: Deployment & DevOps (Phase 5)

**Goal**: Deploy backend to Vercel and set up CI/CD

### Backend Deployment

- [ ] T096 [DEVOPS] Create `vercel.json` in backend/:
  ```json
  {
    "functions": {
      "api/**/*.py": {
        "runtime": "python3.12",
        "memory": 1024,
        "maxDuration": 60
      }
    }
  }
  ```
- [ ] T097 [DEVOPS] Create `backend/api/index.py` (Vercel entrypoint):
  ```python
  from mangum import Mangum
  from src.main import app

  handler = Mangum(app)
  ```
- [ ] T098 [DEVOPS] Install Vercel CLI: `npm install -g vercel`
- [ ] T099 [DEVOPS] Deploy backend: `cd backend && vercel deploy --prod`
- [ ] T100 [DEVOPS] Set environment variables in Vercel dashboard

### Database Setup

- [ ] T101 [DEVOPS] Create Neon Postgres database (free tier)
- [ ] T102 [DEVOPS] Run migrations: `alembic upgrade head`
- [ ] T103 [DEVOPS] Create Qdrant Cloud cluster (free tier)
- [ ] T104 [DEVOPS] Upload embeddings to Qdrant Cloud

### CI/CD Pipeline

- [ ] T105 [DEVOPS] Create `.github/workflows/backend-test.yml`:
  - Run pytest on pull requests
  - Check code formatting (black, ruff)
- [ ] T106 [DEVOPS] Update frontend `.github/workflows/deploy.yml` to use production API URL

### Environment Configuration

- [ ] T107 [DEVOPS] Update frontend `.env.local`:
  ```
  VITE_API_URL=https://your-backend.vercel.app
  ```
- [ ] T108 [DEVOPS] Create production environment variables guide in README.md

**Checkpoint**: Backend deployed to Vercel, frontend connects to production API, CI/CD pipeline runs

---

## Phase 13: Testing & Quality Assurance

**Goal**: Ensure code quality and functionality

### Frontend Tests

- [ ] T109 [P] [TEST] Create `tests/components/ActionButtons.test.tsx`:
  - Test button clicks
  - Test modal open/close
  - Test mock API calls
- [ ] T110 [P] [TEST] Create `tests/components/ChatWidget.test.tsx`:
  - Test message sending
  - Test chat history display
  - Test error handling
- [ ] T111 [TEST] Run frontend tests: `npm test`

### Backend Tests

- [ ] T112 [P] [BACKEND] Create `backend/tests/test_chat.py`:
  - Test chat message endpoint
  - Test RAG query with mock Qdrant
  - Test rate limiting
- [ ] T113 [P] [BACKEND] Create `backend/tests/test_auth.py`:
  - Test session creation
  - Test OAuth flow (mocked)
  - Test user profile endpoints
- [ ] T114 [BACKEND] Run backend tests: `pytest`

### Performance Testing

- [ ] T115 [TEST] Run Lighthouse audit on deployed site (target >90)
- [ ] T116 [TEST] Test mobile responsiveness on real devices
- [ ] T117 [TEST] Measure backend response times (target <3s for chat)

**Checkpoint**: All tests pass, Lighthouse scores >90, mobile responsive, APIs performant

---

## Phase 14: Content Creation & Documentation

**Goal**: Add sample course content and documentation

### Sample Chapters

- [ ] T118 [P] [CONTENT] Create 3-5 chapters for Module 1 (ROS 2):
  - Introduction, Nodes, Topics, Services, Actions
- [ ] T119 [P] [CONTENT] Create 2-3 chapters for Module 2 (Simulation)
- [ ] T120 [P] [CONTENT] Create 2-3 chapters for Module 3 (NVIDIA Isaac)
- [ ] T121 [P] [CONTENT] Create 2-3 chapters for Module 4 (VLA)

### Documentation

- [ ] T122 [DOC] Update README.md with:
  - Project overview
  - Setup instructions (link to quickstart.md)
  - Technology stack
  - Contributing guidelines
- [ ] T123 [DOC] Create CONTRIBUTING.md with development workflow
- [ ] T124 [DOC] Add code comments and JSDoc to components
- [ ] T125 [DOC] Create API documentation (OpenAPI specs already in contracts/)

**Checkpoint**: Sample content available, documentation complete, project ready for contributors

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 0 (Setup)**: No dependencies - start here
- **Phase 1-2 (Frontend Core)**: Depends on Phase 0
- **Phase 3-4 (Action Buttons & Chat UI)**: Depends on Phase 1-2
- **Phase 5-6 (Responsive & Deployment)**: Depends on Phase 3-4 (MVP complete)
- **Phase 7-8 (Backend & RAG)**: Can start in parallel with Phase 1-6 (independent)
- **Phase 9 (Integration)**: Depends on Phase 6 (frontend MVP) AND Phase 8 (backend ready)
- **Phase 10-11 (Auth & Personalization)**: Depends on Phase 9
- **Phase 12 (Deployment)**: Depends on Phase 11
- **Phase 13 (Testing)**: Ongoing, but final tests depend on Phase 12
- **Phase 14 (Content)**: Can be done anytime after Phase 1

### Critical Path (MVP)

1. Phase 0 → Phase 1 → Phase 2 → Phase 5 → Phase 6 (Frontend MVP deployed)
2. Phase 7 → Phase 8 (Backend RAG ready)
3. Phase 9 (Integration - requires both frontend and backend)

### Parallel Opportunities

- **Setup Phase**: T004, T005 can run together
- **Module Creation**: T007-T010 can run in parallel
- **Sample Chapters**: T012-T015 can run in parallel
- **Responsive CSS**: T040-T043 can run in parallel
- **Backend Models**: Create user.py, chat_message.py, user_progress.py together
- **API Routes**: Chat, translation, auth routes can be developed in parallel
- **Tests**: Frontend and backend tests can run in parallel
- **Content**: All sample chapter creation can happen in parallel

---

## Implementation Strategy

### MVP First (Weeks 1-2)

**Goal**: Deploy functional static site with UI

1. Complete Phase 0-6 (Setup → Frontend MVP → Deployment)
2. **STOP and VALIDATE**: Test deployed site, verify Lighthouse scores, get user feedback
3. Deploy to GitHub Pages

### Backend Integration (Weeks 3-4)

**Goal**: Add AI features

1. Complete Phase 7-9 (Backend → RAG → Integration)
2. **STOP and VALIDATE**: Test chatbot responses, verify API performance
3. Deploy backend to Vercel

### Authentication & Personalization (Weeks 5-6)

**Goal**: User accounts and progress tracking

1. Complete Phase 10-11 (Auth → Progress)
2. **STOP and VALIDATE**: Test auth flow, verify progress tracking
3. Final production deployment

### Polish & Launch (Week 7)

**Goal**: Production-ready launch

1. Complete Phase 12-14 (Deployment → Testing → Content)
2. Final QA, performance optimization
3. Public launch

---

## Notes

- **Parallel Execution**: Tasks marked [P] can run simultaneously if team has multiple developers
- **Checkpoints**: Validate after each phase before proceeding
- **Rollback**: Each phase is independent; can disable features without breaking previous phases
- **Feature Flags**: Use environment variables to toggle backend-dependent features
- **Error Handling**: All components must have error boundaries and graceful degradation
- **Performance**: Monitor bundle size, API response times, Lighthouse scores continuously

---

**Task Status**: 0 / 125 complete
**Estimated Timeline**: 6-7 weeks (MVP in 2 weeks)
**Next Steps**: Start with T001 (Install Node.js) and proceed sequentially through Phase 0
