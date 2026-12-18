from dbms.roles.service import RoleService
from sqlalchemy.orm import Session
from dbms.roles.repository import RoleRepository
from dbms.roles.schemas import CreateRole
from dbms.roles.mapper import to_role

class RoleServiceImpl(RoleService):

    def __init__(self, db: Session, repository: RoleRepository):
        self.db = db
        self.repository = repository

    def create(self, data: CreateRole):
        role = to_role(data)
        try:
            self.repository.createRole(role)
            self.db.commit()
            self.db.refresh(role)
            return role
        except Exception:
            self.db.rollback()
            return

        
