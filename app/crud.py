from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, models, auth, database

router = APIRouter(prefix="/comments", tags=["Comments"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{post_id}", response_model=schemas.CommentOut)
def add_comment(post_id: int, comment: schemas.CommentCreate, db: Session = Depends(get_db), user=Depends(auth.get_current_user)):
    new_comment = models.Comment(content=comment.content, post_id=post_id, user_id=user.id)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return schemas.CommentOut(id=new_comment.id, content=new_comment.content, author=user.username, created_at=new_comment.created_at)

@router.get("/{post_id}", response_model=list[schemas.CommentOut])
def list_comments(post_id: int, db: Session = Depends(get_db)):
    comments = db.query(models.Comment).filter(models.Comment.post_id == post_id).all()
    return [schemas.CommentOut(id=c.id, content=c.content, author=c.user.username, created_at=c.created_at) for c in comments]
