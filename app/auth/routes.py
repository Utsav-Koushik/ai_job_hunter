from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.auth.schemas import UserRegister, UserLogin, TokenResponse, UserResponse
from app.auth.service import AuthService
from app.database import get_db

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    user = AuthService.register_user(db, user_data.email, user_data.password, user_data.full_name)
    return UserResponse.from_orm(user)

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    user = AuthService.authenticate_user(db, credentials.email, credentials.password)
    token = AuthService.create_access_token({"sub": user.email})
    return TokenResponse(access_token=token)
