from fastapi import APIRouter, Depends
from dbms.roles.dependencies import get_role_service
from dbms.roles.schemas import RoleResponse, CreateRole
from dbms.roles.service import RoleService

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("/", response_model=RoleResponse)
def create_role(data: CreateRole, service: RoleService = Depends(get_role_service)):
    return service.create(data)