from sqlalchemy.orm import Session
from .models import User
from .utils import safe_db_commit

def create_user(db: Session, username: str, email: str):
    user_data = User(username=username, email=email)
    return safe_db_commit(db, user_data)
