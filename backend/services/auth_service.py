from sqlalchemy.orm import Session
from crud import get_user_by_email, create_user
from schemas import UserCreate
from utils.auth import verify_password, create_access_token

class AuthService:
    def __init__(self, db: Session):
        self.db = db
    
    def authenticate_user(self, email: str, password: str):
        user = get_user_by_email(self.db, correo=email)
        if not user or not verify_password(password, user.password):
            return None
        return user
    
    def create_access_token_for_user(self, user):
        return create_access_token(
            data={
                "user_id": user.id,
                "email": user.correo,
                "role": user.rol,
                "nombre": user.nombre,
                "apellido": user.apellido
            }
        )
    
    def register_user(self, user_data: UserCreate):
        # Verificar si el usuario ya existe
        existing_user = get_user_by_email(self.db, correo=user_data.correo)
        if existing_user:
            raise ValueError("Usuario ya registrado")
        
        return create_user(self.db, user=user_data)
