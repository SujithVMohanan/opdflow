from pydantic import (
    BaseModel,
    EmailStr, 
    Field, 
    field_validator
)


class RegisterRequest(BaseModel):

    name        : str = Field(min_length=2, max_length=100)
    email       : EmailStr
    password    : str = Field(min_length=8, max_length=128)
    phone       : str = Field(min_length=10, max_length=15)


    @field_validator("email")
    @classmethod
    def normalize_email(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("phone")
    @classmethod
    def normalize_phone(cls, v: str) -> str:
        v = v.strip()
        if not v.isdigit():
            raise ValueError("Phone must contain digits only")
        return v


class UserOut(BaseModel):
    id    : str
    name  : str
    email : EmailStr
    phone : str
    role  : str


    @classmethod
    def from_mongo(cls, doc: dict) -> "UserOut":
        return cls(
            id    = str(doc["_id"]),
            name  = doc["name"],
            email = doc["email"],
            phone = doc["phone"],
            role  = doc["role"],
        )





class RegisterResponse(BaseModel):

    user            : UserOut
    access_token    : str
    refresh_token   : str
    token_type      : str = "bearer"

