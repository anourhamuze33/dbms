from abc import ABC, abstractmethod
from dbms.roles.models import Role
from dbms.roles.schemas import RoleResponse

class RoleService(ABC):
    @abstractmethod
    def create(self, user:Role)->RoleResponse:...