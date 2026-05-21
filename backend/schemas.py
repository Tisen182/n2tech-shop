<<<<<<< HEAD
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# User Schemas
class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# Product Schemas
class ProductCreate(BaseModel):
    name: str
    brand: str
    category: str
    price: float
    old_price: Optional[float] = None
    img: str
    badge: Optional[str] = None
    rating: float = 0
    reviews: int = 0
    description: str
    long_description: Optional[str] = None
    features: Optional[List[str]] = None
    specs: Optional[Dict[str, Any]] = None
    in_stock: bool = True


class ProductResponse(BaseModel):
    id: int
    name: str
    brand: str
    category: str
    price: float
    old_price: Optional[float]
    img: str
    badge: Optional[str]
    rating: float
    reviews: int
    description: str
    long_description: Optional[str]
    features: Optional[List[str]]
    specs: Optional[Dict[str, Any]]
    in_stock: bool

    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    old_price: Optional[float] = None
    img: Optional[str] = None
    badge: Optional[str] = None
    rating: Optional[float] = None
    reviews: Optional[int] = None
    description: Optional[str] = None
    long_description: Optional[str] = None
    features: Optional[List[str]] = None
    specs: Optional[Dict[str, Any]] = None
    in_stock: Optional[bool] = None


# Cart Schemas
class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    added_at: datetime
    product: ProductResponse

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    items: List[CartItemResponse]
    total: float

    @property
    def total(self) -> float:
        return sum(float(item.product.price) * item.quantity for item in self.items)


# Order Schemas
class OrderCreate(BaseModel):
    pass


class OrderResponse(BaseModel):
    id: int
    user_id: int
    total: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
=======
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# User Schemas
class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# Product Schemas
class ProductCreate(BaseModel):
    name: str
    brand: str
    category: str
    price: float
    old_price: Optional[float] = None
    img: str
    badge: Optional[str] = None
    rating: float = 0
    reviews: int = 0
    description: str
    long_description: Optional[str] = None
    features: Optional[List[str]] = None
    specs: Optional[Dict[str, Any]] = None
    in_stock: bool = True


class ProductResponse(BaseModel):
    id: int
    name: str
    brand: str
    category: str
    price: float
    old_price: Optional[float]
    img: str
    badge: Optional[str]
    rating: float
    reviews: int
    description: str
    long_description: Optional[str]
    features: Optional[List[str]]
    specs: Optional[Dict[str, Any]]
    in_stock: bool

    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    old_price: Optional[float] = None
    img: Optional[str] = None
    badge: Optional[str] = None
    rating: Optional[float] = None
    reviews: Optional[int] = None
    description: Optional[str] = None
    long_description: Optional[str] = None
    features: Optional[List[str]] = None
    specs: Optional[Dict[str, Any]] = None
    in_stock: Optional[bool] = None


# Cart Schemas
class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    added_at: datetime
    product: ProductResponse

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    items: List[CartItemResponse]
    total: float

    @property
    def total(self) -> float:
        return sum(float(item.product.price) * item.quantity for item in self.items)


# Order Schemas
class OrderCreate(BaseModel):
    pass


class OrderResponse(BaseModel):
    id: int
    user_id: int
    total: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
