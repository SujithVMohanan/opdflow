from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.utils.responses_utils import api_response, AuthError
from app.core.config import get_settings
from app.core.database import (
    connect,
    disconnect,
    ping,
)
from fastapi.exceptions import RequestValidationError
from app.services.user_services import UserService
from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect()
    await UserService.ensure_indexes()
    yield
    await disconnect()


settings = get_settings()

app = FastAPI(
    title="OpdFlow API",
    description="Ops OpdFlow backend API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_ORIGIN,
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(AuthError)
async def auth_error_handler(
    request: Request,
    exc: AuthError,
) -> JSONResponse:
    return api_response.unauthorized(message=exc.message)




app.include_router(auth_router)
app.include_router(users_router)





@app.get("/")
async def root():
    return api_response.ok(
        data={
            "service": "opdflow_api",
            "name": "OpdFlow API",
        },
        message="OpdFlow API is running",
    )


@app.get("/health")
async def health():
    return api_response.ok(
        data={
            "service": "opdflow_api",
            "db": "mongodb",
        },
        message="ok",
    )


@app.get("/ready")
async def ready():
    try:
        result = await ping()
        return api_response.ok(
            data={
                "service": "opdflow_api",
                "mongodb": result,
            },
            message="Ready",
        )
    except Exception as exc:  # noqa: BLE001
        return api_response.service_unavailable(
            message="MongoDB unavailable",
            errors={"detail": str(exc)},
        )






def _format_validation_errors(exc: RequestValidationError) -> dict:
    errors: dict[str, list[str]] = {}
    for err in exc.errors():
        field = err["loc"][-1] if err["loc"] else "body"
        errors.setdefault(str(field), []).append(err["msg"])
    return errors


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    return api_response.bad_request(
        message="Validation failed",
        errors=_format_validation_errors(exc),
    )








if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
