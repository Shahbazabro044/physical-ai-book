---
id: 003
title: Platform Architecture Planning
stage: plan
date: 2026-02-09
surface: agent
model: claude-sonnet-4-5
feature: master
branch: master
user: Shahbaz
command: /sp.plan
labels: ["plan", "architecture", "docusaurus", "fastapi", "rag", "frontend-first"]
links:
  spec: specs/master/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/master/spec.md
 - specs/master/plan.md
 - specs/master/research.md
 - specs/master/data-model.md
 - specs/master/quickstart.md
 - specs/master/contracts/chat-api.yaml
 - specs/master/contracts/translation-api.yaml
 - specs/master/contracts/auth-api.yaml
tests:
 - None (planning phase)
---

## Prompt

You are a Senior AI Software Architect and Technical Project Planner.

Create a complete Spec-Driven Development Plan for a project called:
"Physical AI & Humanoid Robotics AI-Native Textbook Platform".

Project Objective:
Build a Docusaurus-based AI-native technical textbook with an embedded RAG chatbot and future-ready AI learning features.

Development Strategy:
Frontend First Approach.

Phase 1 — Frontend (Primary Focus):
- Setup Docusaurus documentation site
- Create Homepage + Course Landing Page
- Module-based chapter structure
- Sidebar navigation for modules and weeks
- Chapter UI Template
- Action Buttons:
  - Personalize Content
  - Translate to Urdu
  - Ask AI
- Floating Chatbot UI Placeholder
- Responsive modern design

Phase 2 — Backend (Future Integration):
- FastAPI backend structure
- OpenAI Agents / ChatKit integration
- RAG pipeline architecture
- Neon Serverless Postgres database
- Qdrant Cloud vector database

Phase 3 — Advanced Features:
- Authentication with better-auth
- User Profile onboarding questions
- Personalized content engine
- Urdu translation system
- Selected-text question answering

Deliverables Required in Plan:
- System Architecture Diagram (logical)
- Folder Structure
- Feature Breakdown
- Development Phases
- Weekly Milestones
- Component List
- UI Pages List
- Risk Analysis
- Deployment Strategy (GitHub Pages + Vercel)
- Future Scalability Notes

Focus on:
- Clean Architecture
- Modular Components
- AI-Native Learning Experience
- Hackathon Fast Delivery Strategy

## Response snapshot

Created comprehensive Spec-Driven Development Plan for Physical AI & Humanoid Robotics platform with frontend-first strategy.

**Key Deliverables Created**:

1. **spec.md** - Feature specification with 4 prioritized user stories:
   - P1: Browse Course Content (MVP - static site)
   - P2: Chapter Action Buttons (personalize, translate, ask AI)
   - P3: Floating RAG Chatbot (context-aware Q&A)
   - P4: Authentication & User Profiles (progress tracking)

2. **research.md** - Technical research resolving 5 critical decisions:
   - RAG Framework: LlamaIndex (over LangChain, Haystack)
   - OpenAI Model: GPT-4-turbo + GPT-3.5-turbo hybrid
   - Authentication: better-auth with Google/GitHub OAuth
   - Embeddings: text-embedding-3-small (80% cheaper than ada-002)
   - Serverless: Vercel MVP → AWS Lambda at scale

3. **data-model.md** - Complete data model with:
   - Phase 1: Module, Chapter (static Docusaurus)
   - Phase 2: ChatMessage, ChatSession (AI integration)
   - Phase 3: User, UserPreference, UserProgress (personalization)
   - Entity relationships, validation rules, indexes

4. **contracts/** - OpenAPI 3.1 specifications:
   - chat-api.yaml (RAG chatbot endpoints)
   - translation-api.yaml (Urdu translation)
   - auth-api.yaml (better-auth integration)

5. **quickstart.md** - Developer setup guide (Phase 1-3)

6. **plan.md** - Implementation plan with:
   - 3 phases (6 weeks total)
   - 15 milestones per phase
   - Component architecture
   - Risk analysis (6 risks identified, mitigations documented)
   - Deployment strategy (GitHub Pages + Vercel)
   - ADR recommendations (3 significant decisions)

**Architecture Summary**:
- **Frontend**: Docusaurus 3.x + TypeScript + React components
- **Backend**: FastAPI + LlamaIndex + Qdrant + Neon Postgres
- **Deployment**: GitHub Pages (static) + Vercel (serverless functions)
- **Progressive Enhancement**: Phase 1 works independently; Phase 2-3 layer on AI features

**Constitution Compliance**: ✅ All 7 principles satisfied, no violations

**Next Steps**: Run `/sp.tasks` to generate actionable task breakdown

## Outcome

- ✅ Impact: Complete architecture and 6-week implementation roadmap for AI-native educational platform
- 🧪 Tests: Planning phase (no code tests); validation gates in constitution check
- 📁 Files: 8 artifacts created (spec, plan, research, data model, quickstart, 3 API contracts)
- 🔁 Next prompts: `/sp.tasks` for task generation, `/sp.adr` for architectural decision records
- 🧠 Reflection: Frontend-first strategy enables rapid MVP delivery while planning for backend integration. Research phase identified cost-optimized choices (text-embedding-3-small, query routing) critical for sustainability.

## Evaluation notes (flywheel)

- Failure modes observed: None (planning completed successfully)
- Graders run and results (PASS/FAIL): Manual review - PASS (all deliverables complete, constitution aligned, risks mitigated)
- Prompt variant (if applicable): Standard /sp.plan workflow with frontend-first emphasis
- Next experiment (smallest change to try): Generate tasks.md to validate plan granularity and phase dependencies
