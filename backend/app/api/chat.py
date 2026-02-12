"""Chat API routes"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from app.core.models import (
    ChatMessageRequest,
    ChatMessageResponse,
    ChatSessionResponse,
    ChatHistoryResponse,
    ErrorResponse,
)
from app.services.chat_service import get_chat_service
from app.services.rag_service import get_rag_service

router = APIRouter(prefix="/api/v1/chat", tags=["Chat"])


@router.post(
    "/message",
    response_model=ChatMessageResponse,
    responses={
        400: {"model": ErrorResponse},
        429: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    },
)
async def send_message(request: ChatMessageRequest) -> ChatMessageResponse:
    """
    Send a message to the RAG chatbot.

    Includes context from current chapter and conversation history.
    """
    try:
        chat_service = get_chat_service()
        response = await chat_service.process_message(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/history/{session_id}",
    response_model=ChatHistoryResponse,
    responses={
        404: {"model": ErrorResponse},
    },
)
async def get_history(
    session_id: str,
    limit: int = Query(default=10, ge=1, le=50),
) -> ChatHistoryResponse:
    """
    Get chat history for a session.

    Returns the most recent messages up to the specified limit.
    """
    chat_service = get_chat_service()
    session = chat_service.get_session(session_id)

    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")

    return chat_service.get_history(session_id, limit)


@router.post(
    "/session",
    response_model=ChatSessionResponse,
    status_code=201,
)
async def create_session(user_id: Optional[str] = None) -> ChatSessionResponse:
    """
    Create a new chat session.

    Optionally associate with a user ID for authenticated users.
    """
    chat_service = get_chat_service()
    return chat_service.create_session(user_id)


@router.get("/status")
async def get_rag_status():
    """Get RAG service status"""
    rag_service = get_rag_service()
    return {
        "initialized": rag_service.is_initialized,
        "status": "ready" if rag_service.is_initialized else "not_initialized",
    }
