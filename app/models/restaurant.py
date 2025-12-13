from sqlalchemy import Column, Integer, String
from app.db import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, unique=True, index=True)
    address = Column(String(300), nullable=True)
