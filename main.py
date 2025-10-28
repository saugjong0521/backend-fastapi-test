from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import crud
from database import engine, get_db

# 테이블 생성
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Memo API")

@app.get("/")
def read_root():
    return {"message": "Memo API"}

# 메모 생성
@app.post("/memos/", response_model=schemas.MemoResponse, status_code=201)
def create_memo(memo: schemas.MemoCreate, db: Session = Depends(get_db)):
    """메모 생성"""
    return crud.create_memo(db, memo)

# 모든 메모 조회
@app.get("/memos/", response_model=List[schemas.MemoResponse])
def get_all_memos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """모든 메모 조회"""
    return crud.get_all_memos(db, skip, limit)

# 특정 메모 조회 (ID로)
@app.get("/memos/{memo_id}", response_model=schemas.MemoResponse)
def get_memo(memo_id: int, db: Session = Depends(get_db)):
    """ID로 메모 조회"""
    memo = crud.get_memo(db, memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return memo

# 메모 삭제
@app.delete("/memos/{memo_id}")
def delete_memo(memo_id: int, db: Session = Depends(get_db)):
    """메모 삭제"""
    success = crud.delete_memo(db, memo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Memo not found")
    return {"message": "Memo deleted successfully", "id": memo_id}