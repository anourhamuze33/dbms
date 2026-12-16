import enum
from dbms.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum

class RoleName(str, enum.Enum):
    CLIENT = "CLIENT"
    GESTIONNAIRE = "GESTIONNAIRE"
    ADMIN = "ADMIN"

class Role(Base):
    __tablename__ = "roles"
    id:Mapped[int] = mapped_column(primary_key=True)
    nom:Mapped[RoleName] = mapped_column(Enum(RoleName), unique=True, nullable=False)
