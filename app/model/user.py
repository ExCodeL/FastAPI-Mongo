from pydantic import BaseModel, Field
from bson import ObjectId
from datetime import datetime, timezone


class PyObjectId(ObjectId):

    @classmethod
    def __get_validators__(cls):
        """Yield the validator for ObjectId to be used by Pydantic."""
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")



class UserDB(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    email: str = Field(unique=True)
    hashed_password: str
    username: str = Field(unique=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}



