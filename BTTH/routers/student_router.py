from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.student import StudentDetailResponse
from services.student_service import get_student_detail

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/{student_id}", response_model=StudentDetailResponse)
def detail(student_id: int, db: Session = Depends(get_db)):
    return get_student_detail(student_id, db)