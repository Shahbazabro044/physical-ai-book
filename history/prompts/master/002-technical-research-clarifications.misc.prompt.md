---
id: 002
title: Technical Research for RAG Framework and Infrastructure Decisions
stage: misc
date: 2026-02-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: master
branch: master
user: User
command: research
labels: ["research", "rag", "infrastructure", "openai", "authentication", "serverless"]
links:
  spec: D:\phusical-ai\specs\master\spec.md
  ticket: null
  adr: null
  pr: null
files:
  - D:\phusical-ai\specs\master\research.md
tests:
---

## Prompt

Research and resolve the following technical clarifications for the Physical AI & Humanoid Robotics platform:

1. **RAG Framework Choice**: Evaluate LangChain vs LlamaIndex vs Haystack for FastAPI integration. Consider ease of integration with OpenAI, Qdrant support, and serverless compatibility.

2. **OpenAI Model Selection**: Determine optimal model for educational chatbot (GPT-4-turbo vs GPT-3.5-turbo). Consider cost, response quality, and context window for course content.

3. **better-auth Integration**: Research better-auth SDK authentication flow for React + FastAPI. Evaluate OAuth providers (Google, GitHub) and session management for serverless.

4. **Embedding Strategy**: Determine embedding model for RAG (OpenAI text-embedding-3-small vs text-embedding-ada-002). Consider cost per token and Qdrant performance.

5. **Vercel vs AWS Lambda**: Compare serverless platforms for FastAPI deployment. Consider cold start times, pricing, Postgres/Qdrant connectivity.

For each topic, provide:
- **Decision**: Recommended choice
- **Rationale**: Why this choice (2-3 sentences)
- **Alternatives Considered**: What else was evaluated
- **Trade-offs**: Pros/cons of chosen approach
- **Implementation Notes**: Key integration details

Output the findings in markdown format suitable for `research.md` file.

## Response snapshot

Conducted comprehensive technical research across 5 critical architectural decisions for the Physical AI & Humanoid Robotics educational platform. Created detailed `research.md` document with structured analysis of each decision point.

**Key Decisions Made**:

1. **RAG Framework**: Selected LlamaIndex over LangChain and Haystack
   - Rationale: Best suited for educational Q&A, streamlined data ingestion, native Qdrant support, simpler FastAPI integration
   - LangChain deemed too complex for focused RAG use case
   - Haystack's enterprise features exceed MVP requirements

2. **OpenAI Model**: Hybrid approach with GPT-4-turbo (primary) + GPT-3.5-turbo (fallback)
   - GPT-4-turbo for complex technical robotics questions (128k context window)
   - GPT-3.5-turbo for simple queries (cost optimization)
   - Query routing logic to balance quality and cost

3. **Authentication**: better-auth with OAuth (Google, GitHub)
   - TypeScript-first framework ideal for React + FastAPI architecture
   - Built-in session management and 2FA support
   - Framework-agnostic design avoids vendor lock-in

4. **Embedding Model**: text-embedding-3-small
   - 80% cheaper than ada-002 with equal/better performance
   - 1536 dimensions optimal for Qdrant performance
   - Cost estimate: $13 one-time for corpus, $0.20/month queries

5. **Serverless Platform**: Vercel for MVP, AWS Lambda as migration path
   - Vercel provides fastest development iteration for MVP
   - Zero-config deployment, Git integration, global CDN
   - Plan migration to AWS Lambda at >100k requests/month for cost optimization

**Research Methodology**:
- Accessed official documentation (LlamaIndex, LangChain, Haystack, better-auth, Vercel)
- Evaluated integration patterns with FastAPI and serverless environments
- Analyzed cost structures and performance trade-offs
- Considered serverless constraints (cold starts, connection pooling, statelessness)

**Deliverable**: Created comprehensive `research.md` (3,500+ words) with:
- Decision summaries with rationale
- Alternatives analysis and trade-offs
- Detailed implementation notes with code examples
- Cost estimations and optimization strategies
- Migration paths for future scaling
- Risk mitigation strategies
- Implementation priorities (3 phases)

## Outcome

- ✅ Impact: Established foundational technical architecture for Physical AI platform. All 5 critical decisions documented with clear rationale, alternatives, and implementation guidance. Ready for ADR creation and task generation.
- 🧪 Tests: No tests created (research phase). Noted need for retrieval quality validation (precision@5, recall@10 metrics) in implementation phase.
- 📁 Files: Created `D:\phusical-ai\specs\master\research.md` (comprehensive technical research document)
- 🔁 Next prompts:
  - Create ADRs for significant decisions (RAG framework, serverless strategy, embedding model)
  - Update plan.md with implementation details from research findings
  - Generate tasks.md with concrete technical tasks based on decisions
- 🧠 Reflection: Research phase successfully balanced depth of analysis with practical implementation focus. Hybrid approaches (GPT-4/3.5, Vercel→Lambda) provide flexibility for MVP while planning for scale. Cost estimations help justify technical choices to stakeholders.

## Evaluation notes (flywheel)

- Failure modes observed: Limited search results from WebSearch required direct WebFetch to documentation sites. Some URLs returned 403 errors (OpenAI pricing page), required alternative research strategies.
- Graders run and results (PASS/FAIL): N/A (research task, no automated grading)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): For future research tasks, consider starting with direct WebFetch to known documentation sites rather than broad WebSearch queries to reduce search iterations.
