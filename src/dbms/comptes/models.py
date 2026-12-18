import enum
from datetime import datetime, timezone
from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum, String, DateTime, Numeric, ForeignKey
from decimal import Decimal
from dbms.users.models import User



class AccountType(str, enum.Enum):
    COURANT = "COURANT"
    EPARGNE = "EPARGNE"

class AccountStatus(str, enum.Enum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"

class Compte(Base):
    __tablename__ = "comptes"
    id: Mapped[int] = mapped_column(primary_key=True)
    numerocompte: Mapped[str] = mapped_column(String(30), unique=True, index=True, nullable=False)
    solde: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal("0.00"), nullable=False)
    typecompte: Mapped[AccountType] = mapped_column(Enum(AccountType), nullable=False)
    statut: Mapped[AccountStatus] = mapped_column(Enum(AccountStatus), default=AccountStatus.ACTIF)
    dateouverture: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    iduser: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, unique=True)
    owner: Mapped[User] = relationship("User")
