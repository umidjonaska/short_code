from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta

from .schema import TokenData
from app.database.database import get_db
from app.models.users import User
from app.core.config import config
from app.schemas.users import UserStatus


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

MAX_BCRYPT_LENGTH = 72


async def get_password_hash(password: str) -> str:
    # bcrypt 72 bayt limitiga moslash
    password = password[:MAX_BCRYPT_LENGTH]
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password = plain_password[:MAX_BCRYPT_LENGTH]
    return pwd_context.verify(plain_password, hashed_password)


async def get_user(db: AsyncSession, username: str):
    result = await db.execute(
        select(User).where(
            User.username == username,
            User.status == UserStatus.Active.value
        )
    )
    return result.scalar_one_or_none()


async def authenticate_user(db: AsyncSession, username: str, password: str):
    user = await get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.password_hash):
        return False
    return user


async def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=config.app.access_token_expire_minutes)
    to_encode.update({"exp": expire})
    to_encode.update({"sub": data.get("sub")})
    return jwt.encode(to_encode, config.app.secret_key, algorithm=config.app.algorithm)


async def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=config.app.refresh_token_expire_days)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, config.app.secret_key, algorithm=config.app.algorithm)


async def verify_token(token: str):
    try:
        payload = jwt.decode(token, config.app.secret_key, algorithms=[config.app.algorithm])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token yaroqsiz!",
            headers={"WWW-Authenticate": "Bearer"}
        )


async def get_current_user(
        db: AsyncSession = Depends(get_db),
        token: str = Depends(oauth2_scheme)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials!",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = await verify_token(token)
    username: str = payload.get("sub")
    if username is None:
        raise credentials_exception

    user = await get_user(db, username=username)
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    if current_user.status != UserStatus.Active.value:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
    return current_user


async def user_refresh_token_update(db: AsyncSession, username: str, token: str):
    if not token:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Ma'lumot bo'sh")

    stmt = (
        update(User)
        .where(User.username == username)
        .where(User.status == UserStatus.Active.value)
        .values(refresh_token=token)
    )
    await db.execute(stmt)
    await db.commit()
    return True
