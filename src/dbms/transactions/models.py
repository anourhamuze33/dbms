import enum
from datetime import datetime, timezone
from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum, String, DateTime, Numeric
from decimal import Decimal

class TransactionType(str, enum.Enum):
    DEPOT = "DEPOT"
    RETRAIT = "RETRAIT"
    VIREMENT = "VIREMENT"

class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[TransactionType] = mapped_column(Enum(TransactionType), nullable=False)
    montant: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    date: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True)
    motif: Mapped[str | None] = mapped_column(String(255))