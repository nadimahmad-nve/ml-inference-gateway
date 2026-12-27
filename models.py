from datetime import datetime 
from sqlalchemy import Integer, String, Boolean, Float, Text, DateTime, func, ForeignKey, UniqueConstraint, CheckConstraint, Index
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(Text, nullable=False)
    credits: Mapped[int] = mapped_column(Integer, nullable=False, default=100)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    models: Mapped[list["Model"]] = relationship(back_populates="owner")

class Model(Base): 
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(primary_key=True)

    owner_id: Mapped[int] = mapped_column(
    ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    version: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    owner: Mapped["User"] = relationship(back_populates="models")

    logs: Mapped[list["InferenceLog"]] = relationship(back_populates="model")

    __table_args__ = (
        UniqueConstraint("owner_id", "name", "version"),
    )

class InferenceLog(Base): 
    __tablename__ = "inference_logs"

    id: Mapped[int] = mapped_column(primary_key=True) 

    model_id: Mapped[int] = mapped_column(
        ForeignKey("models.id", ondelete="CASCADE"), nullable=False
    )

    input_text: Mapped[str] = mapped_column(Text, nullable=False) 
    prediction: Mapped[str] = mapped_column(String(255), nullable=False)
    confidence: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=func.now())
    latency_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)

    model: Mapped["Model"] = relationship(back_populates="logs")

    __table_args__ = ( 
        CheckConstraint("confidence >= 0 AND confidence <= 1"),
        Index("idx_inference_logs_created_at", "created_at")
    )