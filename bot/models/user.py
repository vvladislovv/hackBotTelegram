"""
Модель пользователя
"""
from sqlalchemy import Column, String, BigInteger, Boolean, JSON
from sqlalchemy.dialects.postgresql import UUID
from database.base import BaseModel
from sqlalchemy.orm import relationship
import uuid


class User(BaseModel):
    """Модель пользователя Telegram"""
    __tablename__ = "users"
    
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    language_code = Column(String(10), default="ru")
    is_bot = Column(Boolean, default=False)
    is_premium = Column(Boolean, default=False)
    is_admin = Column(Boolean, default=False)
    is_blocked = Column(Boolean, default=False)
    extra_data = Column(JSON, nullable=True)
    
    # Связи
    messages = relationship("Message", back_populates="user")
    
    def __repr__(self):
        return f"<User(telegram_id={self.telegram_id}, username={self.username})>"
