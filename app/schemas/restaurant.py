# app/schemas/restaurant.py
from pydantic import BaseModel


class RestaurantBase(BaseModel):
    name: str
    address: str | None = None


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantRead(RestaurantBase):
    id: int

    class Config:
        orm_mode = True
