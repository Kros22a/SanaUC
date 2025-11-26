from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from crud import get_user_by_email, create_user
from schemas import UserCreate, LoginRequest, Token
from utils.auth import verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/register", status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, correo=user.correo)
    if db_user:
        raise HTTPException(status_code=400, detail="Correo ya registrado")
    
    db_user = create_user(db=db, user=user)
    
    access_token = create_access_token(
        data={
            "user_id": db_user.id,
            "email": db_user.correo,
            "role": db_user.rol,
            "nombre": db_user.nombre,
            "apellido": db_user.apellido
        }
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "email": db_user.correo,
            "role": db_user.rol,
            "nombre": db_user.nombre,
            "apellido": db_user.apellido
        }
    }

@router.post("/login")
def login_user(login_request: LoginRequest, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, correo=login_request.email)
    if not db_user or not verify_password(login_request.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )
    
    access_token = create_access_token(
        data={
            "user_id": db_user.id,
            "email": db_user.correo,
            "role": db_user.rol,
            "nombre": db_user.nombre,
            "apellido": db_user.apellido
        }
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "email": db_user.correo,
            "role": db_user.rol,
            "nombre": db_user.nombre,
            "apellido": db_user.apellido
        }
    }
