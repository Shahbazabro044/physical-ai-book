"""RAG Service using LlamaIndex for document retrieval and chat"""
import os
import logging
from pathlib import Path
from typing import Optional, List, Tuple

from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    Settings as LlamaSettings,
)
from llama_index.core.node_parser import MarkdownNodeParser
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.exceptions import UnexpectedResponse

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class RAGService:
    """Service for RAG-based document retrieval and chat"""

    def __init__(self):
        self.settings = get_settings()
        self.index: Optional[VectorStoreIndex] = None
        self.query_engine = None
        self.qdrant_client: Optional[QdrantClient] = None
        self._initialized = False

    @property
    def is_initialized(self) -> bool:
        return self._initialized

    def _setup_llm(self):
        """Configure LlamaIndex LLM settings"""
        if not self.settings.openai_api_key:
            logger.warning("OpenAI API key not set - RAG will not function")
            return False

        # Configure LlamaIndex global settings
        LlamaSettings.llm = OpenAI(
            model="gpt-4-turbo",
            api_key=self.settings.openai_api_key,
            temperature=0.7,
        )
        LlamaSettings.embed_model = OpenAIEmbedding(
            model="text-embedding-3-small",
            api_key=self.settings.openai_api_key,
        )
        return True

    def _setup_qdrant(self) -> Optional[QdrantVectorStore]:
        """Initialize Qdrant vector store"""
        try:
            # Try to connect to Qdrant
            self.qdrant_client = QdrantClient(
                url=self.settings.qdrant_url,
                api_key=self.settings.qdrant_api_key or None,
            )

            # Check if collection exists
            collections = self.qdrant_client.get_collections().collections
            collection_names = [c.name for c in collections]

            if self.settings.qdrant_collection_name not in collection_names:
                logger.info(f"Collection {self.settings.qdrant_collection_name} not found, will be created on first index")

            vector_store = QdrantVectorStore(
                client=self.qdrant_client,
                collection_name=self.settings.qdrant_collection_name,
            )
            return vector_store

        except Exception as e:
            logger.warning(f"Qdrant connection failed: {e}. Using in-memory store.")
            return None

    def _load_documents(self) -> List:
        """Load markdown documents from docs directory"""
        docs_path = Path(self.settings.docs_path)
        if not docs_path.exists():
            # Try relative to backend directory
            backend_dir = Path(__file__).parent.parent.parent
            docs_path = backend_dir / self.settings.docs_path

        if not docs_path.exists():
            logger.error(f"Documents path not found: {docs_path}")
            return []

        logger.info(f"Loading documents from: {docs_path}")

        try:
            reader = SimpleDirectoryReader(
                input_dir=str(docs_path),
                recursive=True,
                required_exts=[".md", ".mdx"],
                exclude=["node_modules", "_category_.json"],
            )
            documents = reader.load_data()
            logger.info(f"Loaded {len(documents)} documents")
            return documents
        except Exception as e:
            logger.error(f"Failed to load documents: {e}")
            return []

    async def initialize(self) -> bool:
        """Initialize the RAG service with documents"""
        if self._initialized:
            return True

        logger.info("Initializing RAG service...")

        # Setup LLM
        if not self._setup_llm():
            logger.error("LLM setup failed")
            return False

        # Load documents
        documents = self._load_documents()
        if not documents:
            logger.warning("No documents loaded - RAG will have empty index")

        # Setup vector store (Qdrant or in-memory fallback)
        vector_store = self._setup_qdrant()

        try:
            # Create index
            if vector_store:
                storage_context = StorageContext.from_defaults(vector_store=vector_store)
                self.index = VectorStoreIndex.from_documents(
                    documents,
                    storage_context=storage_context,
                    show_progress=True,
                )
            else:
                # In-memory fallback
                self.index = VectorStoreIndex.from_documents(
                    documents,
                    show_progress=True,
                )

            # Create query engine
            self.query_engine = self.index.as_query_engine(
                similarity_top_k=3,
                response_mode="compact",
            )

            self._initialized = True
            logger.info("RAG service initialized successfully")
            return True

        except Exception as e:
            logger.error(f"Failed to initialize RAG index: {e}")
            return False

    async def query(
        self,
        question: str,
        chapter_context: Optional[str] = None,
        selected_text: Optional[str] = None,
    ) -> Tuple[str, List[dict], int]:
        """
        Query the RAG system

        Returns:
            Tuple of (response_text, chapter_references, tokens_used)
        """
        if not self._initialized or not self.query_engine:
            return (
                "I'm sorry, but the knowledge base is not yet initialized. Please try again in a moment.",
                [],
                0,
            )

        # Build enhanced query with context
        enhanced_query = question
        if selected_text:
            enhanced_query = f"Context: '{selected_text}'\n\nQuestion: {question}"
        if chapter_context:
            enhanced_query = f"[Current chapter: {chapter_context}]\n\n{enhanced_query}"

        try:
            response = self.query_engine.query(enhanced_query)

            # Extract chapter references from source nodes
            references = []
            if hasattr(response, "source_nodes"):
                for node in response.source_nodes[:3]:
                    metadata = node.node.metadata or {}
                    file_path = metadata.get("file_path", "")
                    # Extract chapter ID from file path
                    chapter_id = self._extract_chapter_id(file_path)
                    references.append({
                        "chapter_id": chapter_id,
                        "title": metadata.get("title", chapter_id),
                        "relevance": round(node.score or 0.5, 2),
                    })

            # Estimate tokens (rough approximation)
            tokens_used = len(enhanced_query.split()) + len(str(response).split()) * 2

            return str(response), references, tokens_used

        except Exception as e:
            logger.error(f"Query failed: {e}")
            return (
                "I encountered an error while processing your question. Please try again.",
                [],
                0,
            )

    def _extract_chapter_id(self, file_path: str) -> str:
        """Extract chapter ID from file path"""
        if not file_path:
            return "unknown"

        path = Path(file_path)
        parts = path.parts

        # Find the docs directory and get relative path
        try:
            docs_idx = parts.index("docs")
            relative_parts = parts[docs_idx + 1 :]
            # Remove file extension
            if relative_parts:
                chapter_id = "/".join(relative_parts)
                if chapter_id.endswith(".md") or chapter_id.endswith(".mdx"):
                    chapter_id = chapter_id.rsplit(".", 1)[0]
                return chapter_id
        except ValueError:
            pass

        return path.stem


# Global singleton instance
_rag_service: Optional[RAGService] = None


def get_rag_service() -> RAGService:
    """Get or create RAG service singleton"""
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service
