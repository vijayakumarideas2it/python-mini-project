from fastapi.responses import JSONResponse

from app.repository import Repository
from app.models.user import User
from app.logging_decorator import log_request_response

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
