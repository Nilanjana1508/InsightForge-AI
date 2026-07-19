"""
Authentication routes for user login, signup, and password management.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models.user import User

router = APIRouter()


class LoginRequest(BaseModel):
    """Request model for login."""
    email: str
    password: str


class LoginResponse(BaseModel):
    """Response model for login."""
    success: bool
    message: str
    user_id: int = None


class SignupRequest(BaseModel):
    """Request model for signup."""
    email: str
    password: str


class SignupResponse(BaseModel):
    """Response model for signup."""
    success: bool
    message: str
    user_id: int = None


class ChangePasswordRequest(BaseModel):
    """Request model for changing password."""
    current_password: str
    new_password: str


class ChangePasswordResponse(BaseModel):
    """Response model for changing password."""
    success: bool
    message: str


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """
    Login endpoint that verifies email and password against stored credentials.

    Args:
        request: LoginRequest with email and password
        db: Database session

    Returns:
        LoginResponse with success status and user_id
    """
    user = db.query(User).filter(User.email == request.email).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not user.verify_password(request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    return LoginResponse(
        success=True,
        message="Login successful",
        user_id=user.id
    )


@router.post("/signup", response_model=SignupResponse)
async def signup(request: SignupRequest, db: Session = Depends(get_db)):
    """
    Signup endpoint that creates a new user with email and password.

    Args:
        request: SignupRequest with email and password
        db: Database session

    Returns:
        SignupResponse with success status and user_id
    """
    existing_user = db.query(User).filter(User.email == request.email).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    new_user = User(email=request.email)
    new_user.set_password(request.password)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return SignupResponse(
        success=True,
        message="Signup successful",
        user_id=new_user.id
    )


@router.post("/change-password", response_model=ChangePasswordResponse)
async def change_password(
    request: ChangePasswordRequest,
    user_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """
    Change password endpoint that updates user password.

    Args:
        request: ChangePasswordRequest with current and new password
        user_id: ID of the user (passed as query parameter)
        db: Database session

    Returns:
        ChangePasswordResponse with success status
    """
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    if not user.verify_password(request.current_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Current password is incorrect"
        )

    user.set_password(request.new_password)
    db.commit()

    return ChangePasswordResponse(
        success=True,
        message="Password changed successfully"
    )

