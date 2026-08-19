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

    def find_user_by_id(self, user_id):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_all_users(self):
        return self.db.query(User).all()

    def update_user(self, user):
        self.db.merge(user)
        self.db.commit()

    def delete_user(self, user):
        self.db.delete(user)
        self.db.commit()