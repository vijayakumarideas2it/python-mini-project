from pydantic import BaseModel

class UserDetail(BaseModel):
    id: int = 0
    name: str
    email: str

    @classmethod
    def from_entity(cls, user):
        return cls(
            id = user.id,
            name=user.name,
            email=user.email
        )