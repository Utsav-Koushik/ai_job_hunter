class AppException(Exception):
    """Base application exception."""
    pass


class NotFoundError(AppException):
    """Raised when a resource is not found."""
    pass


class ForbiddenError(AppException):
    """Raised when access is denied."""
    pass


class UnauthorizedError(AppException):
    """Raised when authentication fails."""
    pass


class ConflictError(AppException):
    """Raised when a resource already exists."""
    pass


class ValidationError(AppException):
    """Raised when validation fails."""
    pass


class BadRequestError(AppException):
    """Raised when request data is invalid."""
    pass


class AIServiceError(AppException):
    """Raised when the AI service fails."""
    pass