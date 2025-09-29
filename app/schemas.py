from pydantic import BaseModel
from datetime import datetime

# User
class UserCreate(BaseModel):
    username: str
    password: str

# Post
class PostCreate(BaseModel):
    content: str

class PostOut(BaseModel):
    id: int
    content: str
    author: str
    likes: int
    created_at: datetime

    class Config:
        orm_mode = True

# Comment
class CommentCreate(BaseModel):
    content: str

class CommentOut(BaseModel):
    id: int
    content: str
    author: str
    created_at: datetime

    class Config:
        orm_mode = True
