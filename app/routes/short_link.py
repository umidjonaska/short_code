from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from app.services.short_link import LinkService
from app.schemas.short_link import Link, LinkCreate
from app.models.users import Users
from app.deps import link_service_dp
from app.auth.service import get_current_user
from app.utils.pagination import get_page_params, PageParams, Page

router = APIRouter()

@router.get("/links/", response_model=Page[Link], summary="Barcha linklar")
async def get_all(
    current_user: Users = Depends(get_current_user),
    page_params: PageParams = Depends(get_page_params),
    _service: LinkService = Depends(link_service_dp)
):
    return await _service.get_all(page_params)

@router.get("/links/{id}/", response_model=Link, summary="Id bo'yicha link")
async def get_one(
    id: int,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp),
):
    link = await _service.get_one(id)
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    return link

@router.get("/{short_code}", summary="Redirect original linkka")
async def redirect_to_original(
    short_code: str,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp),
):
    url = await _service.resolve_short_code(short_code)
    if not url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=url.original_link)

@router.get("/links/by-code/{short_code}", summary="Short code bo‘yicha original link ma’lumotini olish")
async def get_by_short_code(
    short_code: str,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp),
):
    url = await _service.resolve_short_code(short_code)
    if not url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return url  # Bu JSON qaytaradi


@router.post("/links/", response_model=Link, summary="Short link create")
async def create_link(
    payload: LinkCreate,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp),
):
    return await _service.create(user_id=payload.user_id, original_link=payload.original_link)

@router.put("/links/", summary="Linklani o'zgartirish")
async def update(
    id: int,
    payload: LinkCreate,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp)
):
    return await _service.update(id, payload)

@router.delete("/links/", summary="Linkni o'chirish")
async def delete(
    id: int,
    current_user: Users = Depends(get_current_user),
    _service: LinkService = Depends(link_service_dp)
):
    return await _service.delete(id)