import uuid
from datetime import datetime
import enum
from sqlalchemy import Column, String, ForeignKey, DateTime, Integer, Enum
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.db.base import Base

class VisibilityType(str, enum.Enum):
    private = "private"
    public = "public"
    shared = "shared"

class PermissionType(str, enum.Enum):
    view = "view"
    clone = "clone"

class Strategy(Base):
    __tablename__ = "strategies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    visibility = Column(Enum(VisibilityType), default=VisibilityType.private)
    logic_graph = Column(JSONB, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships can be added here if needed, e.g. backref to user
    shares = relationship("StrategyShare", back_populates="strategy")


class StrategyShare(Base):
    __tablename__ = "strategy_shares"

    id = Column(Integer, primary_key=True, index=True)
    strategy_id = Column(UUID(as_uuid=True), ForeignKey("strategies.id"), nullable=False)
    shared_with_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    permission = Column(Enum(PermissionType), default=PermissionType.view)

    strategy = relationship("Strategy", back_populates="shares")
