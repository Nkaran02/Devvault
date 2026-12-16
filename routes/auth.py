from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.user import *
from databases.mysql import *
from models.user import *
from utils.security import *

auth_router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@auth_router.post("/signup", response_model=UseResponse)
def signup(data: UserCreate, db:Session = Depends(get_db)):
    existing_username = db.query(User).filter(
        (User.username == data.username) | (User.email == data.email)
    ).first()

    if existing_username:
        raise HTTPException(
            status_code=409,
            detail="User name already taken or Email already registred"
        )
    


    new_user = User(
        username = data.username,
        email = data.email,
        hashed_password = hash_password(data.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except Exception as e:
        db.rollback()
        print("Sign up Error : ", repr(e))
        raise HTTPException(
            status_code=500,
            detail="Unable to register user"
        )

    return {
        "user_id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.user_role,
        "is_active": None
    }