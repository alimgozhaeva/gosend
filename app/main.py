# app/main.py
from fastapi import FastAPI
from app.db import Base, engine
from app import models 

Base.metadata.create_all(bind=engine)

from app.db import engine
from app.models import Base
from app.api.users import router as users_router
from app.api.auth import router as auth_router
from app.api.restaurants import router as restaurants_router
from app.api.orders import router as orders_router
from app.api.delivery import router as delivery_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="GoSend Backend")


@app.get("/")
async def read_root():
    return {"message": "GoSend API is working!"}


# Подключаем все роутеры
app.include_router(users_router)
app.include_router(auth_router)
app.include_router(restaurants_router)
app.include_router(orders_router)
app.include_router(delivery_router)
from app.seed_data import seed_data
from app.db import SessionLocal

@app.on_event("startup")
def startup_seed():
    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()
