"""Asosiy application"""

from fastapi import FastAPI, APIRouter
from fastapi.responses import ORJSONResponse

from app.core.config import config

from app.routes import users, short_link
from app.auth.login import auth_route

api = APIRouter()

# Users
api.include_router(users.router, tags=["Users"])
api.include_router(short_link.router)
api.include_router(auth_route, tags=["Auth"])  # <-- auth qo'shildi


app = FastAPI(
    title=config.app.app_name,
    description=f"{config.app.app_name} uchun API",
    version='1.0',
    contact={
        'name': 'Odiljon Revmatolog',
        'url': 'https://adminclinic.crud.uz',
    },
    docs_url='/docs',
    redoc_url='/redoc',
    debug=config.debug,
    default_response_class=ORJSONResponse
)


@app.get('/')
async def main():
    return {
        'status': 200,
        'message': 'Umidjon Askaraliev'
    }


app.include_router(api)
