<<<<<<< HEAD
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, JSON, Boolean, DECIMAL
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base
from typing import Optional


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(255), unique=True, index=True)
    password_hash = Column(String(255))
    role = Column(String(20), default="customer")
    created_at = Column(DateTime, default=datetime.utcnow)

    cart_items = relationship("CartItem", back_populates="user", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="user")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    brand = Column(String(100))
    category = Column(String(50), index=True)  # gpu, cpu, mobo, ram, ssd, cooling, psu, case
    price = Column(DECIMAL(10, 2))
    old_price = Column(DECIMAL(10, 2), nullable=True)
    img = Column(String(255))
    badge = Column(String(20), nullable=True)  # new, hot, sale, oos
    rating = Column(Float, default=0)
    reviews = Column(Integer, default=0)
    description = Column(Text)
    long_description = Column(Text, nullable=True)
    features = Column(JSON, nullable=True)  # List of strings
    specs = Column(JSON, nullable=True)
    in_stock = Column(Boolean, default=True)

    cart_items = relationship("CartItem", back_populates="product")


class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    product_id = Column(Integer, ForeignKey("products.id"), index=True)
    quantity = Column(Integer, default=1)
    added_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="cart_items")
    product = relationship("Product", back_populates="cart_items")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    total = Column(DECIMAL(10, 2))
    status = Column(String(50), default="pending")  # pending, paid, shipped, delivered
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="orders")
=======
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, JSON, Boolean, DECIMAL
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base
from typing import Optional


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(255), unique=True, index=True)
    password_hash = Column(String(255))
    role = Column(String(20), default="customer")
    created_at = Column(DateTime, default=datetime.utcnow)

    cart_items = relationship("CartItem", back_populates="user", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="user")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    brand = Column(String(100))
    category = Column(String(50), index=True)  # gpu, cpu, mobo, ram, ssd, cooling, psu, case
    price = Column(DECIMAL(10, 2))
    old_price = Column(DECIMAL(10, 2), nullable=True)
    img = Column(String(255))
    badge = Column(String(20), nullable=True)  # new, hot, sale, oos
    rating = Column(Float, default=0)
    reviews = Column(Integer, default=0)
    description = Column(Text)
    long_description = Column(Text, nullable=True)
    features = Column(JSON, nullable=True)  # List of strings
    specs = Column(JSON, nullable=True)
    in_stock = Column(Boolean, default=True)

    cart_items = relationship("CartItem", back_populates="product")


class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    product_id = Column(Integer, ForeignKey("products.id"), index=True)
    quantity = Column(Integer, default=1)
    added_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="cart_items")
    product = relationship("Product", back_populates="cart_items")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    total = Column(DECIMAL(10, 2))
    status = Column(String(50), default="pending")  # pending, paid, shipped, delivered
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="orders")
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
