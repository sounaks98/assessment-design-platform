from fastapi import HTTPException, status


class PlatformError(Exception):
    """Base application error."""


class NotFoundError(PlatformError):
    pass


class ValidationError(PlatformError):
    pass


def http_not_found(message: str = "Resource not found") -> HTTPException:
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=message)