"""Asosiy application"""

from fastapi import FastAPI, APIRouter
from fastapi.responses import ORJSONResponse

from app.core.config import config

from app.routes import users, short_link

api = APIRouter()

#Users
api.include_router(users.router, tags=["Users"])
api.include_router(short_link.router, tags=["Short_link"])




# Api route
#from app.modules.branches.api import api

# Admin
app = FastAPI(
    title=config.app.app_name,
    description=f"{config.app.app_name} uchun Klinika api",
    version='1.0',
    contact={
        'name': 'Odiljon Revmatolog',
        'url': 'https://adminclinic.crud.uz',
    },
    docs_url='/docs',  # None - dokumentatsiyani o`chirish
    redoc_url='/redoc',  # None - dokumentatsiyani o`chirish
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