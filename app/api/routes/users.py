from fastapi import (
    APIRouter, 
    Depends, 
    Query, 
    Request
)

from app.core.dependencies import get_current_user
from app.schemas.auth import UserOut
from app.services.user_services import UserService
from app.utils.pagination import (
    PaginationParams, 
    pagination_params, paginate
)
from app.utils.responses_utils import api_response

router = APIRouter(
    prefix    = "/users",
    tags      = ["users"]
)


@router.get("/listings")
async def list_users(
    request       : Request,
    pagination    : PaginationParams = Depends(pagination_params),
    role          : str | None = Query(default=None, description="Filter by role"),
    current_user  : dict = Depends(get_current_user),
):
    items, total = await UserService.list_users(
        skip    = pagination.skip,
        limit   = pagination.limit,
        role    = role,
    )

    data = paginate(
                request, 
                items, 
                total, 
                pagination, 
                serializer    = UserOut.from_mongo
                )

    return api_response.ok(
                    data    = data,
                    message = "Users fetched successfully"
                    )