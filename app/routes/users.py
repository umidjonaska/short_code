from fastapi import APIRouter, Depends
from app.services.users import UserService
from app.schemas.users import UserResponse, UserCreate
from app.deps import users_service_dp
from app.utils.pagination import Page, PageParams, get_page_params

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=Page[UserResponse], summary="Barcha userlar ma'lumoti")
async def get_all_users(
    page_params: PageParams = Depends(get_page_params),
    service: UserService = Depends(users_service_dp),
):
    return await service.get_all(page_params)

@router.get("/{user_id}/", response_model=UserResponse, summary="Aniq user ma'lumoti")
async def get_one_user(
    user_id: int,
    service: UserService = Depends(users_service_dp)
):
    return await service.get_one(user_id)

@router.post("/", response_model=UserResponse, status_code=201, summary="Yangi user qo'shish")
async def create_user(
    payload: UserCreate,
    service: UserService = Depends(users_service_dp),
):
    return await service.create(payload)
