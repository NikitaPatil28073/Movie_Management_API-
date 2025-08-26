from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

class NotFoundError(Exception):
    def __init__(self, message: str = "Resource not found"):
        self.message = message

class ValidationAppError(Exception):
    def __init__(self, message: str = "Validation error"):
        self.message = message

def register_exception_handlers(app: FastAPI):
    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(ValidationAppError)
    async def validation_handler(request: Request, exc: ValidationAppError):
        return JSONResponse(status_code=400, content={"detail": exc.message})
