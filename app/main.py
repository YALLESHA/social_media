from fastapi import FastAPI
from .database import Base, engine
from app.routers import users, posts, comments, follows

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Media API")

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(follows.router)
