from sqlalchemy.orm import Session
from crud import get_users, get_user, update_user, delete_user
from schemas import UserUpdate

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_users(self, skip: int = 0, limit: int = 100):
        return get_users(self.db, skip=skip, limit=limit)
    
    def get_user_by_id(self, user_id: int):
        return get_user(self.db, user_id=user_id)
    
    def update_user_service(self, user_id: int, user_data: UserUpdate):
        return update_user(self.db, user_id=user_id, user_data=user_data)
    
    def delete_user_service(self, user_id: int):
        return delete_user(self.db, user_id=user_id)
    
    def get_users_by_role(self, role: str):
        from models import User
        return self.db.query(User).filter(User.rol == role).all()
    
    def get_active_users(self):
        from models import User
        return self.db.query(User).filter(User.activo == True).all()
