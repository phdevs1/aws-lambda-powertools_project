# src/users/service.py
from sqlalchemy.exc import IntegrityError
from .repository import UserRepository
from shared.exceptions import ConflictError, NotFoundError


class UserService:
    def __init__(self, db_session):
        self.db = db_session
        self.repo = UserRepository(db_session)

    def list_users(self):
        return self.repo.get_all()

    def create_user(self, name, email):
        try:
            user = self.repo.create(name, email)
            self.db.commit()
            self.db.refresh(user)
            return user
        except IntegrityError:
            self.db.rollback()
            raise ConflictError("Email already exists")
        except Exception as e:
            self.db.rollback()
            raise e

    def delete_user(self, user_id):
        user = self.repo.delete(user_id)
        if not user:
            raise NotFoundError("User not found")
        self.db.commit()
        return user
