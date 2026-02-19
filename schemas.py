from pydantic import BaseModel, EmailStr, Field, field_validator
import re


class UserCreate(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100, description="Имя пользователя")
    last_name: str = Field(..., min_length=1, max_length=100, description="Фамилия пользователя")
    username: str = Field(..., min_length=3, max_length=50, description="Логин пользователя")
    email: EmailStr = Field(..., description="Email пользователя")
    password: str = Field(..., min_length=8, description="Пароль пользователя (минимум 8 символов)")

    @field_validator('username')
    @classmethod
    def validate_username(cls, v):
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError('Логин может содержать только буквы, цифры, дефис и подчеркивание')
        return v

    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Пароль должен содержать минимум 8 символов')
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "first_name": "Иван",
                "last_name": "Иванов",
                "username": "ivan_ivanov",
                "email": "ivan@example.com",
                "password": "securepassword123"
            }
        }


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str

    class Config:
        from_attributes = True
