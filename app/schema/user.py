from pydantic import BaseModel
from typing import List, Optional, Dict, Union
from datetime import datetime


# User request schemas
class CreateUserRequest(BaseModel):
    email: str
    password: str
    username: str


class User(BaseModel):
    user_id:  str
    email: str | None = None
    username: str
    created_at: datetime


class UserInDB(User):
    hashed_password: str


class ListUsersResponse(BaseModel):
    users: List[User]
    meta: Optional[Dict[str, Union[str, int]]]

class DeleteUserResponse(BaseModel):
    user_id: str

class UpdateUserRequest(BaseModel):
    email: str | None = None
    name: str | None = None
    password: str | None = None

class UpdateUserResponse(BaseModel):
    email: str
    name: str
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None
