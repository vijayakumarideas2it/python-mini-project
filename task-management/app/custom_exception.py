
class UserNotFoundException(Exception):

    def __init__(self, user_id):
        self.user_id = user_id
        super().__init__(f"No user found for given id = {user_id}")