from pydantic import BaseModel, EmailStr, Field 


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password: str
    


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: str
    password: str

class ProductCreate(BaseModel):
    name: str
    description: str
    price: int = Field(..., ge=0)
    image_url: str
    stock: int = Field(..., ge=0)