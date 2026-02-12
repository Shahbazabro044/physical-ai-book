"""FastAPI application entry point"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.models import HealthResponse
from app.api.chat import router as chat_router
from app.services.rag_service import get_rag_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan - startup and shutdown events"""
    # Startup
    logger.info("Starting Physical AI Platform Backend...")
    settings = get_settings()

    # Initialize RAG service
    rag_service = get_rag_service()
    initialized = await rag_service.initialize()

    if initialized:
        logger.info("RAG service initialized successfully")
    else:
        logger.warning("RAG service failed to initialize - chat will return fallback responses")

    yield

    # Shutdown
    logger.info("Shutting down Physical AI Platform Backend...")


# Create FastAPI app
settings = get_settings()
app = FastAPI(
    title="Physical AI Platform - Chat API",
    description="RAG-powered chatbot API for Physical AI & Humanoid Robotics educational platform.",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat_router)


@app.get("/", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint"""
    rag_service = get_rag_service()
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        rag_status="ready" if rag_service.is_initialized else "not_initialized",
    )


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """Alternative health check endpoint"""
    return await health_check()
