from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.core.jwt_manager import decode_token
from app.services.user_services import UserService
from app.utils.responses_utils import AuthError


bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:

    if not credentials:
        raise AuthError("Missing Authorization header")

    try:
        payload = decode_token(credentials.credentials)
    except (ValueError, KeyError) as exc:
        raise AuthError(str(exc)) from exc

    user_id = payload.get("sub")

    if not user_id:
        raise AuthError("Invalid token")

    user = await UserService.get_by_id(user_id)

    if not user:
        raise AuthError("User not found")

    return user


def require_role(*roles: str):

    async def checker(
        user: dict = Depends(get_current_user),
    ) -> dict:

        if user.get("role") not in roles:
            raise AuthError("Insufficient permissions")

        return user

    return checker