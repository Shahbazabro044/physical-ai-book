"""Chat service for managing conversations and sessions"""
import uuid
import logging
from datetime import datetime
from typing import Dict, List, Optional
from collections import defaultdict

from app.core.models import (
    ChatMessageRequest,
    ChatMessageResponse,
    ChatSessionResponse,
    ChatHistoryResponse,
    HistoryMessage,
    ChapterReference,
)
from app.services.rag_service import get_rag_service

logger = logging.getLogger(__name__)


class ChatService:
    """Service for managing chat sessions and messages"""

    def __init__(self):
        # In-memory session storage (replace with database for production)
        self._sessions: Dict[str, Dict] = {}
        self._messages: Dict[str, List[HistoryMessage]] = defaultdict(list)

    def create_session(self, user_id: Optional[str] = None) -> ChatSessionResponse:
        """Create a new chat session"""
        session_id = str(uuid.uuid4())
        created_at = datetime.utcnow()

        self._sessions[session_id] = {
            "session_id": session_id,
            "user_id": user_id,
            "created_at": created_at,
        }

        logger.info(f"Created new session: {session_id}")
        return ChatSessionResponse(session_id=session_id, created_at=created_at)

    def get_session(self, session_id: str) -> Optional[Dict]:
        """Get session by ID"""
        return self._sessions.get(session_id)

    def _ensure_session(self, session_id: Optional[str]) -> str:
        """Ensure session exists, create if needed"""
        if session_id and session_id in self._sessions:
            return session_id

        # Create new session
        new_session = self.create_session()
        return new_session.session_id

    async def process_message(self, request: ChatMessageRequest) -> ChatMessageResponse:
        """Process a chat message and return response"""
        # Ensure session exists
        session_id = self._ensure_session(request.session_id)

        # Store user message
        user_message = HistoryMessage(
            message_id=str(uuid.uuid4()),
            role="user",
            content=request.message,
            timestamp=datetime.utcnow(),
        )
        self._messages[session_id].append(user_message)

        # Query RAG service
        rag_service = get_rag_service()
        response_text, references, tokens_used = await rag_service.query(
            question=request.message,
            chapter_context=request.chapter_context,
            selected_text=request.selected_text,
        )

        # Convert references to ChapterReference models
        chapter_refs = [
            ChapterReference(
                chapter_id=ref["chapter_id"],
                title=ref["title"],
                relevance=ref["relevance"],
            )
            for ref in references
        ]

        # Create response
        message_id = str(uuid.uuid4())
        timestamp = datetime.utcnow()

        # Store assistant message
        assistant_message = HistoryMessage(
            message_id=message_id,
            role="assistant",
            content=response_text,
            timestamp=timestamp,
        )
        self._messages[session_id].append(assistant_message)

        return ChatMessageResponse(
            message_id=message_id,
            session_id=session_id,
            response=response_text,
            chapter_references=chapter_refs,
            model_used="gpt-4-turbo",
            tokens_used=tokens_used,
            timestamp=timestamp,
        )

    def get_history(self, session_id: str, limit: int = 10) -> ChatHistoryResponse:
        """Get chat history for a session"""
        if session_id not in self._sessions:
            return ChatHistoryResponse(
                session_id=session_id,
                messages=[],
                total_count=0,
            )

        messages = self._messages.get(session_id, [])
        total_count = len(messages)

        # Return last N messages
        limited_messages = messages[-limit:] if limit < len(messages) else messages

        return ChatHistoryResponse(
            session_id=session_id,
            messages=limited_messages,
            total_count=total_count,
        )


# Global singleton instance
_chat_service: Optional[ChatService] = None


def get_chat_service() -> ChatService:
    """Get or create chat service singleton"""
    global _chat_service
    if _chat_service is None:
        _chat_service = ChatService()
    return _chat_service
