# services/user_service.py
import uuid
from models.user import User
from repositories.user_repository import UserRepository
from utils.auth import hash_password, verify_password, create_access_token

class UserService:

    
    @staticmethod
    def register(db, data):
        existing = UserRepository.get_by_email(db, data.email)
        if existing:
            return None

        user = User(
            name=data.name,
            email=data.email,
            password=hash_password(data.password)
        )

        return UserRepository.create(db,user)

   

    @staticmethod
    def login(db, data):
       user = UserRepository.get_by_email(db, data.email)

       if not user:
        return None

       if not verify_password(data.password, user.password):
        return None

       token = create_access_token({
        "sub": str(user.id),
        "email": user.email
       })

       return {
        "access_token": token,
        "token_type": "bearer"
       }