from typing import Callable, TypeVar

from fastapi import Query, Request
from pydantic import BaseModel, Field

T = TypeVar("T", bound=BaseModel)


class PaginationParams(BaseModel):

    page    : int = Field(default=1, ge=1, description="Page number, starting at 1")
    limit   : int = Field(default=10, ge=1, le=100, description="Items per page (max 100)")

    @property
    def skip(self) -> int:
        return (self.page - 1) * self.limit


def pagination_params(
    page    : int = Query(default=1, ge=1, description="Page number, starting at 1"),
    limit   : int = Query(default=10, ge=1, le=100, description="Items per page (max 100)"),
) -> PaginationParams:
    return PaginationParams(page=page, limit=limit)


class PageMeta(BaseModel):

    page          : int
    limit         : int
    total_items   : int
    total_pages   : int
    has_next      : bool
    has_prev      : bool
    next          : str | None = None
    prev          : str | None = None


def build_page_meta(request: Request, page: int, limit: int, total_items: int) -> PageMeta:
    total_pages = (total_items + limit - 1) // limit if limit else 0

    def url_for_page(p: int) -> str:
        params = {**dict(request.query_params), "page": str(p)}
        return str(request.url.replace_query_params(**params))

    return PageMeta(
        page          = page,
        limit         = limit,
        total_items   = total_items,
        total_pages   = total_pages,
        has_next      = page < total_pages,
        has_prev      = page > 1,
        next          = url_for_page(page + 1) if page < total_pages else None,
        prev          = url_for_page(page - 1) if page > 1 else None,
    )


def paginate(
    request       : Request,
    items         : list[dict],
    total_items   : int,
    pagination    : PaginationParams,
    serializer    : Callable[[dict], T],
) -> dict:
    meta = build_page_meta(request, pagination.page, pagination.limit, total_items)
    return {
        "items": [serializer(item).model_dump() for item in items],
        "meta": meta.model_dump(),
    }