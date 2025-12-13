from pydantic import BaseModel


class OrderBase(BaseModel):
    user_id: int
    restaurant_id: int
    address: str
    total_price: float


class OrderCreate(OrderBase):
    pass


class OrderRead(OrderBase):
    id: int
    status: str

    class Config:
        from_attributes = True  # для Pydantic v2


class OrderStatusUpdate(BaseModel):
    status: str
