import enum
from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum, ForeignKey

class Virement(Base):
    __tablename__ = "virements"
    idtransaction: Mapped[int] = mapped_column(ForeignKey("transactions.id"), primary_key=True)
    idcomptesource: Mapped[int] = mapped_column(ForeignKey("comptes.id"), nullable=False)
    idcompte_destination: Mapped[int] = mapped_column(ForeignKey("comptes.id"), nullable=False)
