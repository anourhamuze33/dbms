from pydantic import BaseModel, EmailStr, ConfigDict, Field 
from dbms.roles.models import RoleName
from dbms.users.models import UserStatus
from dbms.roles.schemas import RoleResponse

class UserCreate(BaseModel):
    nom: str = Field(min_length=2, max_length=100)
    prenom: str = Field(min_length=2, max_length=100)
    email:EmailStr
    password: str = Field(min_length=8)

class UserUpdate(BaseModel):
    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None

class UserResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: EmailStr
    statut: UserStatus
    role: RoleResponse
    model_config = ConfigDict(from_attributes=True)

class MessageResponse(BaseModel):
    message: str