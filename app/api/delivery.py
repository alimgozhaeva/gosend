# app/api/delivery.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/delivery",
    tags=["delivery"],
)


@router.get("/ping")
def delivery_ping():
    return {"status": "delivery OK"}


@router.get("/")
def list_deliveries():
    # Для лабораторной можно оставить заглушку
    return [
        {"id": 1, "order_id": 1, "courier": "Courier 1", "status": "assigned"},
        {"id": 2, "order_id": 2, "courier": "Courier 2", "status": "on_the_way"},
    ]
