from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.order import Order
from app.schemas.order import (
    OrderCreate,
    OrderRead,
    OrderStatusUpdate,
)

router = APIRouter(
    prefix="/orders",
    tags=["orders"],
)


@router.get("/ping")
def orders_ping():
    return {"status": "orders OK"}


# ✅ Создание заказа
@router.post("/", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    order = Order(
        user_id=payload.user_id,
        restaurant_id=payload.restaurant_id,
        address=payload.address,
        total_price=payload.total_price,
        status="created",
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


# ✅ Получить список всех заказов
@router.get("/", response_model=list[OrderRead])
def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


# ✅ Получить конкретный заказ по ID
@router.get("/{order_id}", response_model=OrderRead)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )
    return order


# ✅ Обновить статус заказа
@router.patch("/{order_id}/status", response_model=OrderRead)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    order.status = payload.status
    db.commit()
    db.refresh(order)
    return order
