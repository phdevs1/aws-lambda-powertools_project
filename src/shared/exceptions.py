# src/shared/exceptions.py
from aws_lambda_powertools import Logger

logger = Logger()


class AppError(Exception):
    """Error base para todos los errores controlados."""

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundError(AppError):
    def __init__(self, message="Resource not found"):
        super().__init__(message, status_code=404)


class ConflictError(AppError):
    def __init__(self, message="Resource already exists"):
        super().__init__(message, status_code=409)


class RequestValidationError(AppError):
    def __init__(self, message="Invalid request data"):
        super().__init__(message, status_code=400)
