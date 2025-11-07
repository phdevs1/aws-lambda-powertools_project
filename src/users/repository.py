# src/users/repository.py
from .models import User


class UserRepository:
    def __init__(self, db_session):
        self.db = db_session

    def get_all(self):
        return self.db.query(User).all()

    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def create(self, name: str, email: str):
        """Solo crea y agrega a la sesión (sin commit)."""
        new_user = User(name=name, email=email)
        self.db.add(new_user)
        return new_user

    def delete(self, user_id: int):
        user = self.db.query(User).filter(User.id == user_id).first()
        if user:
            self.db.delete(user)
        return user
