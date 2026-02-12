# Technical Research Findings
# Physical AI & Humanoid Robotics Platform

**Date**: 2026-02-09
**Status**: Complete
**Related Documents**: [spec.md](./spec.md), [plan.md](./plan.md)

## Executive Summary

This document captures technical research and architectural decisions for the Physical AI & Humanoid Robotics educational platform. Five critical technical clarifications were investigated to inform implementation choices.

---

## 1. RAG Framework Selection

### Decision: **LlamaIndex**

### Rationale
LlamaIndex provides the most streamlined path for building educational RAG systems. It offers 100+ LLM integrations including native OpenAI support, 50+ vector database connectors including Qdrant, and specializes in data ingestion with built-in connectors for various document formats (PDFs, APIs, SQL). Its high-level query and chat engine abstractions reduce boilerplate code for FastAPI integration, making it ideal for rapid development of an educational chatbot.

### Alternatives Considered

**LangChain**:
- **Pros**: Most popular (#1 downloaded, 100k+ GitHub stars, 90M monthly downloads), extensive ecosystem with 1000+ integrations, strong community support
- **Cons**: More complex abstraction layers, heavier framework with steeper learning curve, better suited for complex agent workflows rather than focused RAG applications
- **Why not chosen**: Overkill for educational chatbot; added complexity without proportional benefit for our use case

**Haystack**:
- **Pros**: Production-ready with Kubernetes support, serializable pipelines, cloud-agnostic deployment, strong enterprise features, no vendor lock-in philosophy
- **Cons**: Smaller community than LangChain/LlamaIndex, more oriented toward enterprise search than educational applications
- **Why not chosen**: Enterprise-grade features exceed current requirements; LlamaIndex offers better developer experience for MVP

### Trade-offs

**Advantages**:
- Purpose-built for data retrieval and Q&A workflows
- Lower learning curve with sensible defaults
- Excellent documentation for beginners and advanced users
- Direct FastAPI integration patterns available
- Specialized data connectors reduce custom pipeline code

**Disadvantages**:
- Smaller community than LangChain (fewer Stack Overflow answers)
- Less suitable if we later need complex agent workflows with tool-calling
- Fewer third-party tutorials and examples compared to LangChain

### Implementation Notes

1. **Installation**: `pip install llama-index llama-index-vector-stores-qdrant`
2. **FastAPI Integration Pattern**:
   ```python
   from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
   from llama_index.vector_stores.qdrant import QdrantVectorStore
   from fastapi import FastAPI

   # Initialize in FastAPI startup
   @app.on_event("startup")
   async def startup_event():
       documents = SimpleDirectoryReader("./course_content").load_data()
       vector_store = QdrantVectorStore(client=qdrant_client, collection_name="courses")
       index = VectorStoreIndex.from_documents(documents, vector_store=vector_store)
       app.state.query_engine = index.as_query_engine()
   ```
3. **Key Modules**:
   - `llama_index.core.VectorStoreIndex` - Core indexing
   - `llama_index.core.query_engine` - Query interface
   - `llama_index.core.chat_engine` - Conversational interface for multi-turn chat
4. **Qdrant Integration**: Native support via `llama-index-vector-stores-qdrant` package
5. **Serverless Compatibility**: Stateless query engines work well with Vercel/Lambda; pre-build indexes

---

## 2. OpenAI Model Selection

### Decision: **GPT-4-turbo** (with GPT-3.5-turbo as fallback for simple queries)

### Rationale
GPT-4-turbo offers superior reasoning capabilities critical for explaining complex Physical AI and robotics concepts. Educational content requires nuanced understanding, accurate technical explanations, and ability to break down sophisticated topics like ROS 2 architectures, NVIDIA Isaac Sim, and Vision-Language-Action models. The 128k token context window enables processing entire course chapters for better context-aware responses. While GPT-3.5-turbo is cost-effective, GPT-4-turbo's quality justifies the cost for an educational platform where accuracy is paramount.

### Alternatives Considered

**GPT-3.5-turbo**:
- **Pros**: Significantly cheaper (~90% cost reduction), faster response times, sufficient for basic Q&A
- **Cons**: Limited reasoning for complex technical topics, smaller context window (16k tokens), may struggle with advanced robotics concepts
- **Why not full adoption**: Educational accuracy cannot be compromised; cost savings don't justify potential misinformation

**Hybrid Approach** (Recommended Implementation):
- Use GPT-4-turbo for: complex technical questions, multi-step reasoning, chapter summarization, personalized learning paths
- Use GPT-3.5-turbo for: simple definition lookups, navigation help, translation tasks, UI interactions
- Implement query routing logic based on complexity classification

### Trade-offs

**Advantages**:
- **Higher Quality**: Better comprehension of technical robotics terminology
- **Larger Context**: Can process multiple chapters (128k tokens) for cross-referencing
- **Better Follow-up**: Maintains conversational context for multi-turn educational dialogues
- **Code Understanding**: Superior for explaining ROS 2 code snippets and Gazebo simulations

**Disadvantages**:
- **Cost**: Approximately 10-20x more expensive per token than GPT-3.5-turbo
  - GPT-4-turbo: ~$0.01/1k input tokens, ~$0.03/1k output tokens
  - GPT-3.5-turbo: ~$0.0005/1k input tokens, ~$0.0015/1k output tokens
- **Latency**: Slightly slower response times (typically 1-3 seconds vs. sub-second)
- **Budget Risk**: Costs can escalate with high usage; requires rate limiting

### Implementation Notes

1. **Cost Optimization Strategy**:
   - Implement caching for frequently asked questions (Redis/Upstash)
   - Set per-user rate limits (10 GPT-4 queries/hour, unlimited GPT-3.5)
   - Pre-generate chapter summaries during build time (not runtime)

2. **Query Routing Logic**:
   ```python
   def select_model(query: str, history_length: int) -> str:
       # Route to GPT-4-turbo if:
       if contains_technical_keywords(query) or \
          query.count("?") > 1 or \
          history_length > 3 or \
          len(query) > 100:
           return "gpt-4-turbo"
       return "gpt-3.5-turbo"
   ```

3. **Context Window Management**:
   - Chunk large chapters into sections (< 8k tokens each)
   - Use LlamaIndex's semantic chunking for better retrieval
   - Include relevant code snippets only (don't send entire codebases)

4. **Monitoring**:
   - Track cost per query in application logs
   - Alert when daily spend exceeds threshold
   - A/B test quality differences for specific query types

---

## 3. better-auth Integration

### Decision: **better-auth with OAuth (Google, GitHub)**

### Rationale
better-auth provides a TypeScript-first, comprehensive authentication solution that bridges React frontend and FastAPI backend seamlessly. It offers built-in OAuth support for Google and GitHub, session management, and two-factor authentication out of the box. The framework is designed to be framework-agnostic, making it suitable for React + FastAPI architecture. Its "set it up once and it just works" philosophy aligns with rapid MVP development while maintaining production-grade security.

### Alternatives Considered

**NextAuth.js**:
- **Pros**: Industry standard, massive community, excellent Next.js integration
- **Cons**: Primarily designed for Next.js full-stack apps, requires adapter patterns for separate backend APIs, less straightforward with FastAPI
- **Why not chosen**: Overhead for non-Next.js architectures; better-auth is more backend-agnostic

**Auth0/Clerk**:
- **Pros**: Managed solutions, zero authentication code to maintain, excellent security
- **Cons**: Vendor lock-in, recurring costs scale with users, less control over authentication flow
- **Why not chosen**: Want self-hosted solution with more control; avoiding vendor lock-in for core identity system

**Custom JWT Implementation**:
- **Pros**: Full control, no dependencies, learning opportunity
- **Cons**: High security risk, requires deep OAuth expertise, time-consuming, maintenance burden
- **Why not chosen**: Reinventing the wheel; authentication is too critical to build from scratch

### Trade-offs

**Advantages**:
- **TypeScript Native**: Type-safe authentication flows reduce runtime errors
- **OAuth Ready**: Google and GitHub providers work out of the box
- **Session Management**: Built-in session handling with database persistence
- **Multi-tenant Support**: Organization features available if platform scales
- **Framework Agnostic**: Works with React + FastAPI architecture
- **2FA Built-in**: Two-factor authentication available for future enhancement

**Disadvantages**:
- **Newer Framework**: Smaller community compared to NextAuth.js (fewer resources/tutorials)
- **Documentation Gaps**: May require reading source code for advanced use cases
- **Backend Integration**: Requires careful session validation on FastAPI side
- **Serverless Compatibility**: Session storage needs external database (cannot use in-memory)

### Implementation Notes

1. **Architecture Overview**:
   ```
   React Client → better-auth client SDK → FastAPI Backend → better-auth verification
                                              ↓
                                         PostgreSQL (session store)
   ```

2. **React Setup**:
   ```typescript
   // lib/auth-client.ts
   import { createAuthClient } from "better-auth/client"

   export const authClient = createAuthClient({
     baseURL: process.env.VITE_API_URL,
     socialProviders: ["google", "github"],
   })
   ```

3. **FastAPI Middleware**:
   ```python
   from fastapi import Depends, HTTPException
   from better_auth import verify_session

   async def get_current_user(authorization: str = Header(None)):
       if not authorization:
           raise HTTPException(status_code=401)

       session = await verify_session(authorization)
       if not session:
           raise HTTPException(status_code=401)

       return session.user
   ```

4. **OAuth Provider Configuration**:
   - Google: Register app in Google Cloud Console, get client ID/secret
   - GitHub: Register OAuth app in GitHub settings, get client ID/secret
   - Store credentials in environment variables (`.env` file, never commit)

5. **Session Storage**:
   - Use Vercel Postgres or Neon for serverless-compatible database
   - Configure connection pooling for Lambda/Vercel Functions
   - Session table auto-created by better-auth migration

6. **Serverless Considerations**:
   - Stateless session verification (check database on each request)
   - Use connection pooling (PgBouncer) to avoid exhausting database connections
   - Cache session validation results in Redis for 5-minute TTL (optional optimization)

7. **Security Checklist**:
   - Enable HTTPS only (no HTTP in production)
   - Set secure cookie flags (`httpOnly`, `secure`, `sameSite`)
   - Implement CSRF protection (better-auth handles this)
   - Rate limit authentication endpoints (10 attempts per 15 minutes)
   - Rotate session secrets regularly

---

## 4. Embedding Strategy

### Decision: **text-embedding-3-small**

### Rationale
OpenAI's text-embedding-3-small offers the best balance of cost, performance, and quality for educational content retrieval. It provides 1536-dimensional embeddings with improved performance over ada-002 at approximately 80% lower cost. For an educational platform with frequent queries, cost efficiency is critical while maintaining high retrieval accuracy. Benchmarks show text-embedding-3-small matches or exceeds ada-002 performance on most retrieval tasks while being significantly cheaper. Qdrant efficiently handles 1536-dimensional vectors with minimal performance impact.

### Alternatives Considered

**text-embedding-ada-002**:
- **Pros**: Proven track record, widely used, well-documented, 1536 dimensions
- **Cons**: 5x more expensive than text-embedding-3-small, older model with lower performance on newer benchmarks
- **Why not chosen**: Superseded by text-embedding-3-small in both cost and quality metrics

**text-embedding-3-large**:
- **Pros**: Highest quality embeddings, 3072 dimensions, best performance on complex retrieval
- **Cons**: 2x cost of text-embedding-3-small, higher dimensionality increases Qdrant storage and query latency
- **Why not chosen**: Overkill for educational content; marginal quality improvements don't justify 2x cost

**Open-source Models (e.g., sentence-transformers)**:
- **Pros**: Zero API costs, full control, can run locally or on own infrastructure
- **Cons**: Requires hosting/infrastructure, lower quality than OpenAI embeddings, maintenance burden, cold start issues in serverless
- **Why not chosen**: OpenAI's quality and serverless compatibility outweigh cost savings

### Trade-offs

**Advantages**:
- **Cost Effective**: ~$0.00002 per 1k tokens (vs. ~$0.0001 for ada-002)
  - Embedding 1 million tokens: ~$20 (vs. ~$100 for ada-002)
- **High Performance**: Superior retrieval accuracy on MTEB benchmarks
- **Efficient Dimensions**: 1536 dimensions strike balance between quality and storage
- **Qdrant Optimized**: Qdrant handles 1536-dim vectors with HNSW indexing efficiently
- **Serverless Friendly**: API-based (no model hosting), sub-second latency

**Disadvantages**:
- **API Dependency**: Requires OpenAI API (external dependency, rate limits)
- **Vendor Lock-in**: Switching embedding models later requires re-indexing entire corpus
- **Batch Limits**: OpenAI limits 2048 embeddings per batch (manage chunking)
- **Cost at Scale**: While cheaper than ada-002, costs still scale with corpus size

### Implementation Notes

1. **Embedding Generation**:
   ```python
   from openai import OpenAI

   client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

   def generate_embeddings(texts: list[str]) -> list[list[float]]:
       response = client.embeddings.create(
           model="text-embedding-3-small",
           input=texts,
           encoding_format="float"  # or "base64" for efficiency
       )
       return [item.embedding for item in response.data]
   ```

2. **Qdrant Collection Configuration**:
   ```python
   from qdrant_client import QdrantClient
   from qdrant_client.models import Distance, VectorParams

   client = QdrantClient(url=os.getenv("QDRANT_URL"))

   client.create_collection(
       collection_name="course_content",
       vectors_config=VectorParams(
           size=1536,  # text-embedding-3-small dimension
           distance=Distance.COSINE,
       ),
   )
   ```

3. **Chunking Strategy for Course Content**:
   - **Chunk Size**: 512 tokens per chunk (optimal for educational content)
   - **Overlap**: 50 tokens between chunks (preserve context)
   - **Metadata**: Store `{chapter_id, module_id, chunk_index, heading}` for filtering
   - **Semantic Boundaries**: Split at section headings when possible

4. **Batch Processing**:
   - Process embeddings in batches of 100 texts (avoid rate limits)
   - Implement exponential backoff for rate limit errors
   - Pre-compute embeddings during build/deployment (not at query time)

5. **Cost Estimation**:
   - Assume 500 pages × 1000 words/page × 1.3 tokens/word = 650k tokens
   - Embedding cost: 650k tokens × $0.00002/1k = **$13 one-time**
   - Query cost: 100 tokens/query × 10k queries/month × $0.00002/1k = **$0.20/month**
   - Total first year: ~$15 (negligible)

6. **Re-indexing Strategy**:
   - Version embeddings with content hash (detect changes)
   - Incremental updates: only re-embed changed chapters
   - Store embedding version in metadata for future migrations

7. **Quality Validation**:
   - Create 20-30 test queries with ground truth answers
   - Measure retrieval precision@5 and recall@10
   - Target: >80% precision, >90% recall for technical queries

---

## 5. Serverless Platform Selection

### Decision: **Vercel (with AWS Lambda as future migration path)**

### Rationale
Vercel provides the most streamlined deployment experience for FastAPI + React applications with built-in Python 3.12+ support, automatic HTTPS, global CDN, and zero-configuration deployments. For MVP development, Vercel's developer experience (Git-based deployments, preview environments, instant rollbacks) significantly accelerates iteration speed. Vercel's edge network reduces latency for global users accessing educational content. While AWS Lambda offers more control and potentially lower long-term costs, Vercel's simplicity is ideal for initial launch. Migration to AWS Lambda remains straightforward if future requirements (VPC, custom compute, cost optimization) necessitate it.

### Alternatives Considered

**AWS Lambda**:
- **Pros**: More control, cost-effective at scale, VPC support for private databases, mature ecosystem, can use Provisioned Concurrency to eliminate cold starts
- **Cons**: More complex setup (API Gateway, IAM, CloudWatch), slower development iteration, requires DevOps expertise
- **Why not full adoption for MVP**: Complexity overhead not justified until proven product-market fit; Vercel faster for MVP

**Cloudflare Workers**:
- **Pros**: Excellent cold start times (<50ms), global edge network, competitive pricing
- **Cons**: Limited Python support (requires WASM compilation), FastAPI compatibility issues, smaller ecosystem
- **Why not chosen**: Python/FastAPI support immature; Vercel has better Python runtime

**Fly.io / Railway**:
- **Pros**: Persistent VMs (no cold starts), simple deployment, Postgres included
- **Cons**: Not true serverless (always-on costs), less scalable than Lambda/Vercel for traffic spikes
- **Why not chosen**: Prefer serverless cost model (pay per invocation) for uncertain traffic patterns

### Trade-offs

**Advantages (Vercel)**:
- **Zero Config**: `vercel deploy` handles everything (no API Gateway, no IAM policies)
- **Git Integration**: Automatic deployments on push, preview URLs for PRs
- **Edge Network**: Global CDN for static assets, reduced latency
- **Developer Experience**: Instant rollbacks, environment variables UI, logs dashboard
- **Built-in Features**: Automatic HTTPS, custom domains, serverless functions out of the box
- **Python 3.12+**: Modern Python runtime with pip/pyproject.toml support

**Disadvantages (Vercel)**:
- **Cost at Scale**: More expensive than AWS Lambda at high request volumes
  - Vercel: $20/month Pro tier, then per-request pricing
  - AWS Lambda: Pay only for compute time, typically cheaper at scale
- **Cold Starts**: Python functions can have 1-3 second cold starts (no Provisioned Concurrency equivalent)
- **Vendor Lock-in**: Migration to AWS requires rewriting deployment config
- **Limited Control**: Cannot customize runtime environment, VPC not available
- **Max Execution Time**: 60 seconds on Pro plan (vs. 15 minutes on AWS Lambda)

**Advantages (AWS Lambda for future migration)**:
- **Cost Efficiency**: ~70% cheaper at >100k requests/month
- **VPC Support**: Private database connections, secure networking
- **Provisioned Concurrency**: Eliminate cold starts by keeping functions warm
- **Longer Timeouts**: Up to 15 minutes execution time
- **Fine-grained IAM**: Better security controls

**Disadvantages (AWS Lambda)**:
- **Setup Complexity**: API Gateway, CloudFormation/Terraform, IAM roles
- **Cold Starts**: 1-5 seconds for Python FastAPI (without Provisioned Concurrency)
- **Debugging**: More complex logging (CloudWatch), harder to troubleshoot

### Implementation Notes

**Phase 1: Vercel (MVP - Months 0-6)**

1. **Project Structure**:
   ```
   /api
     └── index.py          # FastAPI entrypoint
   /vercel.json            # Configuration
   /requirements.txt       # Python dependencies
   ```

2. **Vercel Configuration** (`vercel.json`):
   ```json
   {
     "functions": {
       "api/**/*.py": {
         "memory": 1024,
         "maxDuration": 60,
         "runtime": "python3.12"
       }
     },
     "env": {
       "OPENAI_API_KEY": "@openai-api-key",
       "QDRANT_URL": "@qdrant-url",
       "DATABASE_URL": "@postgres-url"
     }
   }
   ```

3. **FastAPI Entrypoint** (`api/index.py`):
   ```python
   from fastapi import FastAPI
   from mangum import Mangum  # ASGI adapter for serverless

   app = FastAPI()

   @app.get("/")
   def root():
       return {"message": "Physical AI Platform API"}

   handler = Mangum(app)  # Required for Vercel
   ```

4. **Database Connection (Vercel Postgres)**:
   ```python
   from sqlalchemy import create_engine
   from sqlalchemy.pool import NullPool  # Critical for serverless

   engine = create_engine(
       os.getenv("DATABASE_URL"),
       poolclass=NullPool,  # Disable pooling for serverless
   )
   ```

5. **Cold Start Optimization**:
   - Keep function size <50MB (exclude unnecessary dependencies)
   - Use lazy imports (import libraries only when needed)
   - Pre-initialize LlamaIndex query engine in global scope (outside handler)
   - Cache compiled regex, templates, config in global variables

6. **Monitoring**:
   - Use Vercel Analytics for function execution time
   - Set up Sentry for error tracking
   - Monitor cold start rates (aim for <20% of requests)

**Phase 2: AWS Lambda Migration (Post-MVP if needed)**

*Trigger migration if*:
- Monthly Vercel costs exceed $200
- Require VPC for secure database access
- Need >60 second execution times
- Want fine-grained cost control

*Migration Steps*:
1. Use AWS CDK or Serverless Framework for infrastructure
2. Deploy FastAPI with Mangum adapter (same code works)
3. Set up API Gateway REST API or HTTP API
4. Configure Provisioned Concurrency (2-5 instances) to eliminate cold starts
5. Use AWS RDS Proxy for database connection pooling
6. Migrate environment variables to AWS Secrets Manager

**Database Connectivity (Critical for Both Platforms)**

1. **Use Serverless-Compatible Postgres**:
   - Vercel Postgres (Neon under the hood)
   - Neon (native serverless, connection pooling built-in)
   - Supabase (generous free tier, connection pooler included)

2. **Connection Pooling**:
   - **Never** use SQLAlchemy connection pooling in serverless (`poolclass=NullPool`)
   - Use external pooler (PgBouncer, Neon's built-in pooler)
   - Set low `connect_timeout` (5 seconds) to fail fast

3. **Qdrant Connectivity**:
   - Use Qdrant Cloud (fully managed, no VPC required)
   - Or self-host Qdrant on Fly.io with public endpoint + API key auth
   - Connection is stateless (HTTP/gRPC), works well with serverless

**Cost Comparison (Estimated)**

*Assumptions*: 50k API requests/month, 500ms avg execution, 512MB memory

| Platform | Monthly Cost | Cold Starts | Setup Time |
|----------|-------------|-------------|------------|
| **Vercel** | $20-40 | 15-20% | 1 hour |
| **AWS Lambda** | $5-15 | 5-10% (with Provisioned Concurrency: 0%) | 8-16 hours |

**Decision Matrix for Migration**:
```
Stay on Vercel if:
- Still validating product-market fit
- Request volume <100k/month
- Team lacks AWS expertise
- Cold starts acceptable (<3s)

Migrate to AWS Lambda if:
- Request volume >100k/month
- Need VPC (private databases)
- Cold starts unacceptable
- Want cost optimization (>50% savings)
```

---

## Decision Summary Table

| Topic | Decision | Key Rationale | Migration Path |
|-------|----------|---------------|----------------|
| **RAG Framework** | LlamaIndex | Best for educational Q&A, native Qdrant support | Can add LangChain later for agents |
| **OpenAI Model** | GPT-4-turbo (primary) + GPT-3.5-turbo (fallback) | Quality critical for education, hybrid approach for cost control | Monitor costs, adjust routing |
| **Authentication** | better-auth | TypeScript-native, OAuth ready, framework-agnostic | Stable long-term choice |
| **Embeddings** | text-embedding-3-small | 80% cheaper than ada-002, equal/better quality | Re-index if better models emerge |
| **Serverless Platform** | Vercel (MVP), AWS Lambda (future) | Fast iteration, simple deployment, migrate at scale | Plan migration at 100k req/month |

---

## Implementation Priorities

### Phase 1 (MVP - Weeks 1-4)
1. Set up Vercel deployment with FastAPI
2. Integrate LlamaIndex with Qdrant
3. Implement text-embedding-3-small for course content
4. Deploy basic RAG chatbot with GPT-4-turbo
5. Add better-auth with Google OAuth

### Phase 2 (Post-MVP - Weeks 5-8)
1. Add GitHub OAuth provider
2. Implement query routing (GPT-4-turbo vs GPT-3.5-turbo)
3. Set up cost monitoring and rate limiting
4. Optimize cold starts (lazy imports, caching)
5. Create test suite for retrieval quality

### Phase 3 (Scale - Months 3-6)
1. Monitor Vercel costs, plan AWS Lambda migration if needed
2. Evaluate text-embedding-3-large for complex queries
3. Add session caching (Redis/Upstash) for frequent queries
4. Implement A/B testing for model quality/cost trade-offs
5. Consider LangChain if agent workflows become necessary

---

## Risk Mitigation

### Cost Overruns
- **Risk**: OpenAI API costs exceed budget with high usage
- **Mitigation**: Implement per-user rate limits (10 GPT-4 queries/hour), cache frequent questions, pre-generate chapter summaries

### Cold Start Latency
- **Risk**: 3+ second cold starts degrade user experience
- **Mitigation**: Keep function size <50MB, lazy imports, pre-initialize LlamaIndex, migrate to AWS Provisioned Concurrency if needed

### Vendor Lock-in
- **Risk**: Dependence on Vercel/OpenAI creates switching costs
- **Mitigation**: Use Mangum adapter (works on AWS Lambda), abstract OpenAI calls behind interface, plan migration paths

### Data Privacy
- **Risk**: User queries sent to OpenAI may contain sensitive information
- **Mitigation**: Add ToS disclaimer, anonymize logs, consider self-hosted models for GDPR compliance if required

---

## Next Steps

1. **Create ADR** for significant decisions:
   - ADR-001: RAG Framework Selection (LlamaIndex)
   - ADR-002: Serverless Platform Strategy (Vercel → AWS Lambda)
   - ADR-003: Embedding Model Choice (text-embedding-3-small)

2. **Update plan.md** with implementation details from this research

3. **Generate tasks.md** with concrete technical tasks based on decisions

4. **Set up monitoring** for cost tracking and performance metrics

---

## References

### Documentation
- [LlamaIndex Documentation](https://developers.llamaindex.ai/python/framework/)
- [LangChain Official Site](https://www.langchain.com/)
- [Haystack Framework](https://haystack.deepset.ai/)
- [better-auth Documentation](https://www.better-auth.com/)
- [Vercel Python Runtime](https://vercel.com/docs/functions/runtimes/python)
- [OpenAI API Pricing](https://openai.com/api/pricing/)

### Technical Resources
- Qdrant vector database integrations with RAG frameworks
- FastAPI serverless deployment patterns
- OpenAI embeddings performance benchmarks
- AWS Lambda vs Vercel cost comparisons

---

**Document Status**: Complete
**Last Updated**: 2026-02-09
**Next Review**: After MVP deployment (Week 4)
