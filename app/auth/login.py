from fastapi import Depends, APIRouter, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm

from .schema import Refresh, UserResponse, TokenResponse
from .service import (
    authenticate_user,
    create_access_token,
    create_refresh_token,
    verify_token,
    get_user,
    user_refresh_token_update,
    get_current_active_user
)
from app.database.database import get_db
from app.models.users import User

auth_route = APIRouter(prefix="/auth", tags=["Auth"])


@auth_route.post("/token", summary='Access Token uchun login qiling')
async def login_for_access_token(
        db: AsyncSession = Depends(get_db),
        form_data: OAuth2PasswordRequestForm = Depends()
) -> TokenResponse:
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login yoki parol xato!",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = await create_access_token(data={"sub": user.username})
    refresh_token = await create_refresh_token(data={"sub": user.username})

    await user_refresh_token_update(db, user.username, refresh_token)

    return {
        "user": user,
        "role": user.role.value,
        "token_type": "bearer",
        "access_token": access_token,
        "refresh_token": refresh_token
    }


@auth_route.post("/refresh_token", summary='Refresh token orqali access token olish')
async def refresh_access_token(
        refresh: Refresh,
        db: AsyncSession = Depends(get_db)
) -> TokenResponse:

    decode_token = await verify_token(refresh.token)
    username: str = decode_token.get('sub')
    if username is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token yaroqsiz!")

    user = await get_user(db, username)
    if user is None or user.refresh_token != refresh.token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token yaroqsiz!")

    access_token = await create_access_token(data={"sub": user.username})
    refresh_token = await create_refresh_token(data={"sub": user.username})

    await user_refresh_token_update(db, user.username, refresh_token)

    return {
        "user": user,
        "role": user.role.value,
        "token_type": "bearer",
        "access_token": access_token,
        "refresh_token": refresh_token,
    }


@auth_route.get("/me", summary='O`zingiz haqingizda to`liq ma`lumot')
async def read_current_user(
        current_user: User = Depends(get_current_active_user)
) -> UserResponse:
    return current_user
