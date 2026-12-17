class DBMSException(Exception):

    status_code = 400
    code = "DBMS_ERROR"

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

class ResourceNotFound(DBMSException):
    status_code = 404
    code = "RESOURCE_NOT_FOUND"

class ConflictError(DBMSException):
    status_code = 409
    code = "CONFLICT"

class BusinessRuleError(DBMSException):
    status_code = 422
    code = "BUSINESS_RULE_VIOLATION"

class ForbiddenError(DBMSException):
    status_code = 403
    code = "FORBIDDEN"