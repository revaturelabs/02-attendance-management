class AppException(Exception):
    def __init__(self, status_code: int, error_code: str, message: str):
        self.status_code = status_code
        self.error_code = error_code
        self.message = message


class ResourceNotFoundException(AppException):
    def __init__(self, resource: str, identifier: str):
        super().__init__(
            404, "RESOURCE_NOT_FOUND", f"{resource} '{identifier}' not found"
        )


class DuplicateResourceException(AppException):
    def __init__(self, field: str, value: str):
        super().__init__(
            409, "DUPLICATE_RESOURCE", f"A record with {field} '{value}' already exists"
        )


class ForbiddenException(AppException):
    def __init__(self, action: str):
        super().__init__(
            403, "FORBIDDEN", f"You do not have permission to {action}"
        )


class ValidationException(AppException):
    def __init__(self, message: str):
        super().__init__(422, "VALIDATION_ERROR", message)


class ConflictException(AppException):
    def __init__(self, message: str):
        super().__init__(409, "CONFLICT", message)
