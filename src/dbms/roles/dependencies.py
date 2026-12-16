from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column, Relationship
from sqlalchemy import String, ForeignKey, DateTime
from datetime import datetime, timezone





class Affectation(Base):
    __tablename__ = "Affectations"
    id: Mapped[int] = mapped_column(primary_key=True)
    idclient: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False, unique=True)
    idgestionnaire: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    date_affectation: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))