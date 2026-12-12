#defining how the data should enter and leave the api

from pydantic import BaseModel,EmailStr,ConfigDict, Field


#defining how the users data should be get accessed
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=3, max_length=15)


class UseResponse(BaseModel):
    user_id : int
    username: str
    email: EmailStr
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

