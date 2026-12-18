from pydantic import BaseModel, ConfigDict

class CreateRole(BaseModel):
    nom: str

class RoleResponse(BaseModel):
    id: int
    nom: str
    model_config = ConfigDict(from_attributes=True)