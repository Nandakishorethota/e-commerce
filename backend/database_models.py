from sqlalchemy import Column, Integer, String, Boolean
from backend.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(
        String,
        unique=True,
        nullable=False
    )

    phone = Column(String)

    password = Column(String)

    is_admin = Column(Boolean, default=False)

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    description = Column(String)

    price = Column(Integer, nullable=False)

    image_url = Column(String)

    stock = Column(Integer, default=0)

    is_active = Column(Boolean, default=True)