from app.models.user import User

class Repository:

    def __init__(self, db):
        self.db = db

    def find_user_by_email(self, email):
        return self.db.query(User).filter(User.email == email).first()

    def save_user(self, user):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user