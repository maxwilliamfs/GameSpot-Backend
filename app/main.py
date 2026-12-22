from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.auth import auth_routers
from app.routers.games import games_router
from app.routers.cart import cart_router
from app.routers.users import users_router
from app.services.auth import create_adm

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_adm()
    yield

app = FastAPI(lifespan=lifespan)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routers)
app.include_router(cart_router)
app.include_router(games_router)
app.include_router(users_router)
