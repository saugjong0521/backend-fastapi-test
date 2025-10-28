from sqlalchemy.orm import Session
import models
import schemas

def create_memo(db: Session, memo: schemas.MemoCreate):
    db_memo = models.Memo(content=memo.content)
    db.add(db_memo)
    db.commit()
    db.refresh(db_memo)
    return db_memo

def get_memo(db: Session, memo_id: int):
    return db.query(models.Memo).filter(models.Memo.id == memo_id).first()

def get_all_memos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Memo).offset(skip).limit(limit).all()

def delete_memo(db: Session, memo_id: int):
    db_memo = db.query(models.Memo).filter(models.Memo.id == memo_id).first()
    if db_memo:
        db.delete(db_memo)
        db.commit()
        return True
    return False