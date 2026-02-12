# Quickstart Guide: Physical AI & Humanoid Robotics Platform

**Last Updated**: 2026-02-09
**Target Audience**: Developers setting up local development environment
**Prerequisites**: Node.js 18+, Git, Code editor (VS Code recommended)

---

## Phase 1: Frontend Setup (Docusaurus)

### 1. Clone Repository

```bash
git clone https://github.com/your-org/phusical-ai.git
cd phusical-ai
```

### 2. Install Dependencies

```bash
npm install
# or
yarn install
```

### 3. Start Development Server

```bash
npm run start
```

Visit `http://localhost:3000` to see the site.

### 4. Project Structure Overview

```
phusical-ai/
├── docs/                    # Course content (markdown)
│   ├── intro.md
│   ├── module-01-ros2/
│   ├── module-02-simulation/
│   ├── module-03-isaac/
│   └── module-04-vla/
├── src/
│   ├── components/          # React components
│   ├── pages/               # Custom pages
│   ├── services/            # API integration
│   └── css/                 # Styles
├── static/                  # Static assets
├── docusaurus.config.js     # Docusaurus config
└── sidebars.js              # Sidebar navigation
```

### 5. Add New Chapter

1. Create markdown file in appropriate module:
   ```bash
   touch docs/module-01-ros2/chapter-05-new-topic.md
   ```

2. Add frontmatter:
   ```markdown
   ---
   id: chapter-05-new-topic
   title: New Topic Title
   sidebar_label: New Topic
   sidebar_position: 5
   description: Brief description
   keywords: [ros2, new-topic]
   estimated_time: 30
   difficulty: intermediate
   ---

   # New Topic Title

   Content here...
   ```

3. Chapter auto-appears in sidebar (no manual config needed).

### 6. Customize Theme

Edit `src/css/custom.css`:

```css
:root {
  --ifm-color-primary: #2e8555;
  --ifm-color-primary-dark: #29784c;
  /* Add custom colors */
}
```

### 7. Build for Production

```bash
npm run build
```

Static site generated in `build/` directory.

### 8. Deploy to GitHub Pages

```bash
npm run deploy
```

Or use GitHub Actions (see `.github/workflows/deploy.yml`).

---

## Phase 2: Backend Setup (FastAPI + RAG)

### 1. Install Python Dependencies

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create `.env` file:

```bash
OPENAI_API_KEY=sk-...
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-qdrant-key
DATABASE_URL=postgresql://user:pass@host:5432/dbname
```

### 3. Initialize Database

```bash
python -m alembic upgrade head
```

### 4. Generate Embeddings (One-time)

```bash
python scripts/generate_embeddings.py --docs-path ../docs
```

This creates vector embeddings for all course content.

### 5. Start Backend Server

```bash
uvicorn src.main:app --reload --port 8000
```

API available at `http://localhost:8000`.

### 6. Test API Endpoints

```bash
curl http://localhost:8000/api/v1/health

curl -X POST http://localhost:8000/api/v1/chat/message \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "550e8400-e29b-41d4-a716-446655440000",
    "message": "What is ROS 2?",
    "chapterContext": "module-01-ros2/chapter-01-introduction"
  }'
```

### 7. Connect Frontend to Backend

Update `.env.local` in frontend:

```bash
VITE_API_URL=http://localhost:8000
```

Restart frontend dev server.

---

## Phase 3: Authentication Setup

### 1. Configure better-auth

Create `src/lib/auth.ts`:

```typescript
import { createAuthClient } from "better-auth/client"

export const authClient = createAuthClient({
  baseURL: process.env.VITE_API_URL,
  socialProviders: ["google", "github"],
})
```

### 2. Register OAuth Apps

**Google**:
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create OAuth 2.0 credentials
3. Add authorized redirect: `http://localhost:3000/auth/callback/google`
4. Copy Client ID and Secret

**GitHub**:
1. Go to [GitHub Developer Settings](https://github.com/settings/developers)
2. Create OAuth App
3. Authorization callback: `http://localhost:3000/auth/callback/github`
4. Copy Client ID and Secret

### 3. Add to Backend `.env`

```bash
BETTER_AUTH_SECRET=your-secret-key-here
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret
```

### 4. Test Authentication Flow

1. Click "Sign In" button
2. Select OAuth provider
3. Complete OAuth flow
4. Check user profile loads

---

## Common Development Tasks

### Run All Tests

```bash
# Frontend tests
npm test

# Backend tests
cd backend
pytest
```

### Lint Code

```bash
# Frontend
npm run lint

# Backend
cd backend
ruff check .
```

### Format Code

```bash
# Frontend
npm run format

# Backend
cd backend
black .
```

### Generate API Client

```bash
# Generate TypeScript client from OpenAPI spec
npm run generate-api-client
```

### Check Lighthouse Score

```bash
npm run build
npx serve build
# Open Chrome DevTools → Lighthouse → Run audit
```

---

## Troubleshooting

### Frontend won't start
- Check Node.js version: `node --version` (should be 18+)
- Clear cache: `rm -rf node_modules package-lock.json && npm install`

### Backend errors
- Verify environment variables loaded: `python -c "import os; print(os.getenv('OPENAI_API_KEY'))"`
- Check database connection: `python scripts/test_db_connection.py`

### Embeddings generation fails
- Ensure `docs/` directory has markdown files
- Check OpenAI API key valid
- Verify Qdrant connection: `curl $QDRANT_URL/health`

### Authentication redirect loop
- Check callback URLs match in OAuth app settings
- Clear browser cookies
- Verify `BETTER_AUTH_SECRET` is set

---

## Next Steps

1. **Content**: Add chapters to `docs/` directory
2. **Components**: Build UI components in `src/components/`
3. **API Integration**: Connect frontend to backend endpoints
4. **Testing**: Write tests for components and API
5. **Deployment**: Set up CI/CD pipeline

---

## Resources

- [Docusaurus Documentation](https://docusaurus.io/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LlamaIndex Documentation](https://developers.llamaindex.ai/)
- [better-auth Documentation](https://www.better-auth.com/)
- [Project README](../README.md)

---

**Need Help?**
- Check [GitHub Issues](https://github.com/your-org/phusical-ai/issues)
- Review [API Contracts](./contracts/)
- Read [Data Model](./data-model.md)
