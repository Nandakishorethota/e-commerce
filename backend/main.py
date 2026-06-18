from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import users, auth

from backend.database import engine
from backend import database_models
from backend.routers import users
from backend.routers import products


app = FastAPI(
    title="Ecommerce API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create tables
database_models.Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(products.router)



@app.get("/")
def home():
    return {
        "message": "Ecommerce API Running"
    }