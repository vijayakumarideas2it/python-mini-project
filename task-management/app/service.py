from fastapi.responses import JSONResponse

from app.repository import Repository
from app.models.user import User
from app.dto.user_detail import UserDetail
from app.logging_decorator import log_request_response
from app.custom_exception import UserNotFoundException

class Service:

    def __init__(self, db):
        self.repository = Repository(db)

    @log_request_response
    def create_user(self, request):
        existing_user = self.repository.find_user_by_email(request.email)

        if existing_user:
            return JSONResponse(
                status_code=409,
                content={
                    "message": "Email already exists"
                }
            )

        user = User(
            name=request.name,
            email=request.email
        )

        created_user = self.repository.save_user(user)
        request.id = created_user.id

        return {
            "message": "User Created Successfully",
            "user": request
        }

    def __get_user(self, user_id):
        existing_user = self.repository.find_user_by_id(user_id)
        if existing_user is None:
            raise UserNotFoundException(user_id)

        return existing_user

    def get_user_detail_by_id(self, user_id):
        existing_user = self.__get_user(user_id)

        user_detail = UserDetail(id=existing_user.id,
                                 name=existing_user.name,
                                 email=existing_user.email)
        return {
            "message": "User details fetched Successfully",
            "user": user_detail
        }


    def update_user(self, request):
        existing_user = self.__get_user(request.id)

        existing_user.name = request.name
        existing_user.email = request.email
        self.repository.update_user(existing_user)

        return {
            "message" : "User Updated Successfully",
            "user": request
        }

    def delete_user(self, user_id):
        existing_user = self.__get_user(user_id)

        self.repository.delete_user(existing_user)
        return {
            "message": "User Deleted Successfully",
            "user_id": user_id
        }

    def get_all_user(self):
        all_users = self.repository.get_all_users()

        return {
            "message": "User list fetched Successfully",
            "users": [UserDetail.from_entity(user) for user in all_users]
        }