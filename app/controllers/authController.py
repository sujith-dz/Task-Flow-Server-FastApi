from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User, Role
from app.schemas import LoginRequest, SignupRequest, AuthResponse, UserResponse
from app.auth import verify_password, get_password_hash, create_access_token


def signup(user_data: SignupRequest, db: Session) -> AuthResponse:
    """Register a new user"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    new_user = User(
        email=user_data.email,
        password=hashed_password,
        name=user_data.name,
        role=Role.USER
    )
    
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create user: {str(e)}"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": new_user.id})
    
    return AuthResponse(
        token=access_token,
        user=UserResponse.model_validate(new_user)
    )


def login(credentials: LoginRequest, db: Session) -> AuthResponse:
    """Login user"""
    print(credentials.email, credentials.password, '---------------email and password')
    user = db.query(User).filter(User.email == credentials.email).first()
    print(user.email, '---------------user')
    
    if not user or not verify_password(credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    # if not user.isActive:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="User account is inactive"
    #     )
    
    # # Create access token
    # access_token = create_access_token(data={"sub": user.id})
    
    # return AuthResponse(
    #     token=access_token,
    #     user=UserResponse.model_validate(user)
    # )
