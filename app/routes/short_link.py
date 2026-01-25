from fastapi import APIRouter, Depends, status
from fastapi.responses import RedirectResponse

from app.services.short_link import LinkService
from app.schemas.short_link import (
    ShortLinkCreate,
    ShortLinkUpdate,
    ShortLinkResponse,
)
from app.models.users import User
from app.deps import link_service_dp
from app.auth.service import get_current_user
from app.utils.pagination import Page, PageParams, get_page_params

router = APIRouter(
    prefix="/links",
    tags=["Short Links"]
)

@router.get("/", response_model=Page[ShortLinkResponse])
async def get_all_links(
    page_params: PageParams = Depends(get_page_params),
    current_user: User = Depends(get_current_user),
    service: LinkService = Depends(link_service_dp),
):
    return await service.get_all(page_params)

@router.get("/{link_id}/", response_model=ShortLinkResponse)
async def get_link_by_id(
    link_id: int,
    current_user: User = Depends(get_current_user),
    service: LinkService = Depends(link_service_dp),
):
    return await service.get_one(link_id)

@router.post("/", response_model=ShortLinkResponse, status_code=status.HTTP_201_CREATED)
async def create_short_link(
    payload: ShortLinkCreate,
    current_user: User = Depends(get_current_user),
    service: LinkService = Depends(link_service_dp),
):
    link = await service.create(payload=payload, user_id=current_user.id)
    return ShortLinkResponse.from_orm(link)


@router.put("/{link_id}/", response_model=ShortLinkResponse)
async def update_short_link(
    link_id: int,
    payload: ShortLinkUpdate,
    current_user: User = Depends(get_current_user),
    service: LinkService = Depends(link_service_dp),
):
    link = await service.update(link_id=link_id, payload=payload, user_id=current_user.id)
    return ShortLinkResponse.from_orm(link)


@router.delete("/{link_id}/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_short_link(
    link_id: int,
    current_user: User = Depends(get_current_user),
    service: LinkService = Depends(link_service_dp),
):
    await service.delete(link_id=link_id, user_id=current_user.id)


@router.get("/r/{short_code}", include_in_schema=False)
async def redirect_to_original(
    short_code: str,
    service: LinkService = Depends(link_service_dp),
):
    link = await service.resolve_short_code(short_code)
    return RedirectResponse(url=link.original_link, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
