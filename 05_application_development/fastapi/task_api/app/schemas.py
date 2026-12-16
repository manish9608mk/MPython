"""Separate input and output contracts; never expose password hashes."""
from typing import Annotated
from pydantic import BaseModel, ConfigDict, StringConstraints

Username = Annotated[str, StringConstraints(min_length=3, max_length=40,
                                            pattern=r"^[a-zA-Z0-9_]+$")]
Password = Annotated[str, StringConstraints(min_length=12, max_length=128)]
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]

class Registration(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: Username
    password: Password

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: Title

class TaskReplace(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: Title
    done: bool

class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    done: bool
