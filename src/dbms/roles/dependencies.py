from sqlalchemy.orm import Session
from fastapi import Depends
from dbms.core.database import get_db
from dbms.roles.repository import RoleRepository
from dbms.roles.service import RoleService
from dbms.roles.service_impl import RoleServiceImpl

def get_role_service(db: Session = Depends(get_db)):
    repository = RoleRepository(db)
    return RoleServiceImpl(db, repository)