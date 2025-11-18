from pydantic import BaseModel, EmailStr, constr
from typing import Optional


class RequestPasswordReset(BaseModel):
    email: EmailStr


class ResetPassword(BaseModel):
    token: str
    new_password: constr(min_length=8)


class UserOut(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True
