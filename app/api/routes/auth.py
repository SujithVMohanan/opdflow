


from fastapi import APIRouter
from pymongo.errors import DuplicateKeyError

from app.core.jwt_manager import create_token
from app.schemas.auth import (
    RegisterRequest, 
    RegisterResponse,
    UserOut
)

from app.services.user_services import UserService
from app.utils.responses_utils import api_response


router = APIRouter(
    prefix    = "/auth",
    tags      = ["auth"]
    )


@router.post("/register")
async def register(payload: RegisterRequest):

    if await UserService.get_by_email(payload.email):
        return api_response.bad_request(
            message="Email already registered"
            )

    if await UserService.get_by_phone(payload.phone):
        return api_response.bad_request(
            message="Phone already registered"
            )

    try:
        user = await UserService.create_user(
            name        = payload.name,
            email       = payload.email,
            phone       = payload.phone,
            password    = payload.password,
        )
    except DuplicateKeyError:
        return api_response.bad_request(
            message="Email or phone already registered"
        )

    token = create_token(
        user_id   = str(user["_id"]),
        email     = user["email"],
        phone     = user["phone"],
        role      = user["role"],
    )

    response = RegisterResponse(
        user=UserOut(
            id=str(user["_id"]),
            name=user["name"],
            email=user["email"],
            phone=user["phone"],
            role=user["role"],
        ),
        access_token=token,
        refresh_token=token,  # For simplicity, using the same token as refresh token
    )

    return api_response.ok(
        data          = response.model_dump(),
        message       = "Registered successfully",
        status_code   = 201
        )