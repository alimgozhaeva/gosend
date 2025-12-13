# app/api/restaurants.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate, RestaurantRead

router = APIRouter(
    prefix="/restaurants",
    tags=["restaurants"],
)


@router.get("/ping")
def restaurants_ping():
    return {"status": "restaurants OK"}


@router.post("/", response_model=RestaurantRead)
def create_restaurant(
    payload: RestaurantCreate,
    db: Session = Depends(get_db),
):
    restaurant = Restaurant(name=payload.name, address=payload.address)
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant


@router.get("/", response_model=list[RestaurantRead])
def list_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()
