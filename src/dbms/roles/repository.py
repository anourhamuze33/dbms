from sqlalchemy.orm import Session
from dbms.roles.models import Role
class RoleRepository():
    def __init__(self, db: Session):
        self.db = db

    def createRole(self, role: Role):
        self.db.add(role)
        self.db.flush()
        return role
