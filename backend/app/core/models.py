"""Pydantic models for API request/response"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
import uuid


class ChatMessageRequest(BaseModel):
    """Request model for chat messages"""
    session_id: Optional[str] = Field(default=None, description="Session UUID")
    message: str = Field(..., min_length=1, max_length=2000, description="User message")
    chapter_context: Optional[str] = Field(default=None, description="Current chapter path")
    selected_text: Optional[str] = Field(default=None, max_length=1000, description="Selected text for context")


class ChapterReference(BaseModel):
    """Reference to a course chapter"""
    chapter_id: str
    title: str
    relevance: float = Field(ge=0, le=1)


class ChatMessageResponse(BaseModel):
    """Response model for chat messages"""
    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    session_id: str
    response: str
    chapter_references: List[ChapterReference] = []
    model_used: str = "gpt-4-turbo"
    tokens_used: int = 0
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ChatSessionResponse(BaseModel):
    """Response for new chat session"""
    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=datetime.utcnow)


class HistoryMessage(BaseModel):
    """Single message in chat history"""
    message_id: str
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime


class ChatHistoryResponse(BaseModel):
    """Response for chat history"""
    session_id: str
    messages: List[HistoryMessage] = []
    total_count: int = 0


class HealthResponse(BaseModel):
    """Health check response"""
    status: str = "healthy"
    version: str = "1.0.0"
    rag_status: str = "not_initialized"
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    detail: Optional[str] = None
    code: str = "INTERNAL_ERROR"
