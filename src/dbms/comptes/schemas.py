from dbms.comptes.models import AccountType, AccountStatus
from decimal import Decimal
from datetime import datetime
from dbms.users.models import User
from pydantic import ConfigDict, BaseModel

class CreateCompte(BaseModel):
    id_user: int
    typeCompte: AccountType

class CompteResponse(BaseModel):
    id: int
    numero_compte: str
    solde:Decimal
    statut: AccountStatus
    dateouverture: datetime
    user: User
    model_config = ConfigDict(from_attributes=True)

