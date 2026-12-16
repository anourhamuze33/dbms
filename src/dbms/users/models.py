
import enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum, String, ForeignKey
from dbms.core.database import Base
from dbms.roles.models import Role
id, nom, prénom, email, statut (ACTIF, BLOQUE), id_role


class UserStatus(str, enum.Enum):
    ACTIF="ACTIF"
    BLOQUE="BLOQUE"

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(100), nullable=False)
    prenom: Mapped[str] = mapped_column(String(100), nullable=False)
    prenom: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, index=True, unique=True)
    statut: Mapped[UserStatus] = mapped_column(Enum(UserStatus), default=UserStatus.ACTIF)
    id_role: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)
    role: Mapped[Role] = relationship()

