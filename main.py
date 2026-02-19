from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import get_db, init_db, User
from schemas import UserCreate, UserResponse
from auth import hash_password

app = FastAPI(
    title="User Management API",
    description="API для управления пользователями с валидацией email и хешированием паролей",
    version="1.0.0"
)


@app.on_event("startup")
def on_startup():
    """Инициализация базы данных при запуске приложения"""
    init_db()


@app.post(
    "/api/users",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создание нового пользователя",
    description="Создает нового пользователя с валидацией email и хешированием пароля"
)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Создание нового пользователя
    
    Обязательные поля:
    - **first_name**: Имя пользователя
    - **last_name**: Фамилия пользователя
    - **username**: Логин пользователя (уникальный, только буквы, цифры, дефис и подчеркивание)
    - **email**: Email пользователя (валидируется)
    - **password**: Пароль пользователя (минимум 8 символов, будет хеширован)
    
    Возвращает:
    - Данные созданного пользователя (без пароля)
    
    Ошибки:
    - 400: Пользователь с таким логином уже существует
    - 422: Ошибка валидации данных
    """
    
    # Проверка существования пользователя с таким логином
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Пользователь с логином '{user_data.username}' уже существует"
        )
    
    # Проверка существования пользователя с таким email
    existing_email = db.query(User).filter(User.email == user_data.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Пользователь с email '{user_data.email}' уже существует"
        )
    
    # Хеширование пароля
    hashed_password = hash_password(user_data.password)
    
    # Создание нового пользователя
    new_user = User(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password
    )
    
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ошибка при создании пользователя. Возможно, пользователь с такими данными уже существует."
        )


@app.get("/api/users/{user_id}", response_model=UserResponse, summary="Получить пользователя по ID")
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Получение информации о пользователе по ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с ID {user_id} не найден"
        )
    return user


@app.get("/api/users", response_model=list[UserResponse], summary="Получить список всех пользователей")
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получение списка всех пользователей с пагинацией"""
    users = db.query(User).offset(skip).limit(limit).all()
    return users


@app.get("/", summary="Корневой эндпоинт")
def root():
    """Корневой эндпоинт API"""
    return {
        "message": "User Management API",
        "version": "1.0.0",
        "endpoints": {
            "create_user": "POST /api/users",
            "get_user": "GET /api/users/{user_id}",
            "get_users": "GET /api/users",
            "docs": "GET /docs"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
