"""
Модель чата
"""
from sqlalchemy import Column, String, BigInteger, Boolean, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from database.base import BaseModel
import uuid


class Chat(BaseModel):
    """Модель чата Telegram"""
    __tablename__ = "chats"
    
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    type = Column(String(50), nullable=False)  # private, group, supergroup, channel
    title = Column(String(255), nullable=True)
    username = Column(String(255), nullable=True)
    description = Column(String(1000), nullable=True)
    invite_link = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)
    extra_data = Column(JSON, nullable=True)
    
    # Связи
    messages = relationship("Message", back_populates="chat")
    
    def __repr__(self):
        return f"<Chat(telegram_id={self.telegram_id}, type={self.type}, title={self.title})>"
