from dbms.core.exceptions import ResourceNotFound, BusinessRuleError, ConflictError

class UserNotFound(ResourceNotFound):
    code = "USER_NOT_FOUND"

class EmailAlreadyExistsError(ConflictError):
    code = "USER_EMAIL_ALREADY_EXISTS"

class UserBlocked(BusinessRuleError):
    code = "USER_BLOCKED"