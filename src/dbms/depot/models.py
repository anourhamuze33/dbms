import enum
from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum, ForeignKey

class Depot(Base):
    __tablename__ = "depots"
    idtransaction: Mapped[int] = mapped_column(ForeignKey("transactions.id"), primary_key=True)
    idcompte: Mapped[int] = mapped_column(ForeignKey("comptes.id"), nullable=False)
