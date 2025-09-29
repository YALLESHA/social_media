from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, auth, database

router = APIRouter(prefix="/follows", tags=["Follows"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{user_id}")
def follow_user(user_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_user)):
    if user_id == current_user.id:
        return {"msg": "You cannot follow yourself"}
    existing = db.query(models.Follow).filter(models.Follow.follower_id == current_user.id, models.Follow.following_id == user_id).first()
    if existing:
        db.delete(existing)
        db.commit()
        return {"msg": "Unfollowed"}
    follow = models.Follow(follower_id=current_user.id, following_id=user_id)
    db.add(follow)
    db.commit()
    return {"msg": "Followed"}

@router.get("/followers/{user_id}")
def get_followers(user_id: int, db: Session = Depends(get_db)):
    followers = db.query(models.Follow).filter(models.Follow.following_id == user_id).all()
    return {"followers": [f.follower_id for f in followers]}

@router.get("/following/{user_id}")
def get_following(user_id: int, db: Session = Depends(get_db)):
    following = db.query(models.Follow).filter(models.Follow.follower_id == user_id).all()
    return {"following": [f.following_id for f in following]}
