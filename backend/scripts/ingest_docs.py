"""Script to manually ingest documents into the RAG vector store"""
import asyncio
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

from dotenv import load_dotenv
load_dotenv(backend_dir / ".env")

from app.services.rag_service import get_rag_service


async def main():
    """Ingest documents into RAG"""
    print("=" * 50)
    print("Physical AI - Document Ingestion")
    print("=" * 50)

    rag_service = get_rag_service()

    print("\nInitializing RAG service...")
    success = await rag_service.initialize()

    if success:
        print("\n✓ Documents successfully ingested into vector store!")
        print(f"  Collection: {rag_service.settings.qdrant_collection_name}")
    else:
        print("\n✗ Failed to initialize RAG service")
        print("  Check your OPENAI_API_KEY and Qdrant configuration")
        sys.exit(1)

    # Test query
    print("\n" + "-" * 50)
    print("Testing RAG with sample query...")
    response, refs, tokens = await rag_service.query("What is ROS 2?")
    print(f"\nQuery: 'What is ROS 2?'")
    print(f"Response: {response[:200]}...")
    print(f"References: {len(refs)} chapters")
    print(f"Tokens used: {tokens}")

    print("\n" + "=" * 50)
    print("Ingestion complete!")


if __name__ == "__main__":
    asyncio.run(main())
