from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

class PlacementAPIException(Exception):
    """Base application exception."""
    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST, error_code: str = "BAD_REQUEST"):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.message)

class EntityNotFoundError(PlacementAPIException):
    def __init__(self, message: str = "Requested resource not found"):
        super().__init__(
            message=message,
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="ENTITY_NOT_FOUND"
        )

class ExternalServiceUnavailableError(PlacementAPIException):
    def __init__(self, message: str = "External service is temporarily unreachable"):
        super().__init__(
            message=message,
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            error_code="EXTERNAL_SERVICE_UNAVAILABLE"
        )

def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(PlacementAPIException)
    async def placement_exception_handler(request: Request, exc: PlacementAPIException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error_code": exc.error_code,
                "message": exc.message,
                "path": request.url.path
            }
        )
