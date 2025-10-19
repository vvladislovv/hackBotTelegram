"""
Модель сообщения
"""
from sqlalchemy import Column, String, BigInteger, Text, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from database.base import BaseModel
import uuid


class Message(BaseModel):
    """Модель сообщения Telegram"""
    __tablename__ = "messages"
    
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    chat_id = Column(UUID(as_uuid=True), ForeignKey("chats.id"), nullable=False)
    text = Column(Text, nullable=True)
    message_type = Column(String(50), nullable=False)  # text, photo, document, etc.
    reply_to_message_id = Column(BigInteger, nullable=True)
    extra_data = Column(JSON, nullable=True)
    
    # Связи
    user = relationship("User", back_populates="messages")
    chat = relationship("Chat", back_populates="messages")
    
    def __repr__(self):
        return f"<Message(telegram_id={self.telegram_id}, text={self.text[:50]}...)>"
