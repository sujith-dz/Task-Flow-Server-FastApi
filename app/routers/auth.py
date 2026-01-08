from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas import LoginRequest, SignupRequest
from app.controllers import authController

router = APIRouter()

@router.post("/signup")
def signup(user_data: SignupRequest, db: Session = Depends(get_db)):
    return authController.signup(user_data, db)

@router.post("/login")
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    return authController.login(credentials, db)
