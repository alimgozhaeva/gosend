# app/models/order.py
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship

from app.db import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), nullable=False, index=True)

    address = Column(String(300), nullable=False)          # куда доставлять
    total_price = Column(Float, default=0.0, nullable=False)

    status = Column(String(50), default="created", nullable=False, index=True)

    user = relationship("User")
    restaurant = relationship("Restaurant")
