from fastapi import APIRouter, Depends

from app.services.users import UserService
from app.schemas.users import UsersResponse, UserPayload
from app.deps import users_service_dp
from app.utils.pagination import Page, PageParams, get_page_params

router = APIRouter()

@router.get("/users/", response_model=Page[UsersResponse], summary="Barcha userlar ma'lumoti")
async def router_get_all(
    page_params: PageParams = Depends(get_page_params),
    _service: UserService = Depends(users_service_dp),
):
    return await _service.get_all(page_params)


@router.get("/users/{user_id}/", summary="Aniq user ma'lumoti")
async def router_get_one(
    user_id: int,
    _service: UserService = Depends(users_service_dp)
):
    return await _service.get_one(user_id)

@router.post("/users/", summary="Yangi user qo'shish", status_code=201)
async def router_create(
    payload: UserPayload,
    _service: UserService = Depends(users_service_dp)
):
    return await _service.create(payload)