from typing import Any

from fastapi.responses import JSONResponse


class ResponseInfo:
    """Common API response envelope for all backend endpoints."""

    def __init__(self) -> None:
        self.response = {
            "status": True,
            "status_code": 200,
            "message": "",
            "data": {},
            "errors": {},
        }

    def ok(
        self,
        data: Any = None,
        message: str = "",
        status_code: int = 200,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status_code,
            content={
                "status": True,
                "status_code": status_code,
                "message": message,
                "data": data if data is not None else {},
                "errors": {},
            },
        )

    def bad_request(
        self,
        message: str = "",
        errors: dict | None = None,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=400,
            content={
                "status": False,
                "status_code": 400,
                "message": message,
                "data": {},
                "errors": errors or {},
            },
        )

    def unauthorized(
        self,
        message: str = "Unauthorized",
        errors: dict | None = None,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=401,
            content={
                "status": False,
                "status_code": 401,
                "message": message,
                "data": {},
                "errors": errors or {},
            },
        )

    def not_found(self, message: str = "Not found") -> JSONResponse:
        return JSONResponse(
            status_code=404,
            content={
                "status": False,
                "status_code": 404,
                "message": message,
                "data": {},
                "errors": {},
            },
        )

    def server_error(
        self,
        message: str = "Something went wrong",
        errors: dict | None = None,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=500,
            content={
                "status": False,
                "status_code": 500,
                "message": message,
                "data": {},
                "errors": errors or {},
            },
        )

    def service_unavailable(
        self,
        message: str = "Service unavailable",
        errors: dict | None = None,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=503,
            content={
                "status": False,
                "status_code": 503,
                "message": message,
                "data": {},
                "errors": errors or {},
            },
        )


api_response = ResponseInfo()







class AuthError(Exception):

    def __init__(self, message: str = "Unauthorized"):
        self.message = message
        super().__init__(message)
