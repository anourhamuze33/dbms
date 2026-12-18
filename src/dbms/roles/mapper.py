from dbms.roles.schemas import CreateRole
from dbms.roles.models import Role
def to_role(dto: CreateRole):
    return Role(**dto.model_dump())