from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, models, auth, database

router = APIRouter(prefix="/posts", tags=["Posts"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.PostOut)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), user=Depends(auth.get_current_user)):
    new_post = models.Post(content=post.content, author_id=user.id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return schemas.PostOut(id=new_post.id, content=new_post.content, author=user.username, likes=0, created_at=new_post.created_at)

@router.get("/", response_model=list[schemas.PostOut])
def list_posts(db: Session = Depends(get_db)):
    posts = db.query(models.Post).all()
    return [
        schemas.PostOut(id=p.id, content=p.content, author=p.author.username, likes=len(p.likes), created_at=p.created_at)
        for p in posts
    ]

@router.post("/{post_id}/like")
def like_post(post_id: int, db: Session = Depends(get_db), user=Depends(auth.get_current_user)):
    existing = db.query(models.Like).filter(models.Like.user_id == user.id, models.Like.post_id == post_id).first()
    if existing:
        db.delete(existing)
        db.commit()
        return {"msg": "Unliked"}
    like = models.Like(user_id=user.id, post_id=post_id)
    db.add(like)
    db.commit()
    return {"msg": "Liked"}
