from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.enrollment import EnrollmentCreate, EnrollmentResponse

from services.enrollment_service import create_enrollment

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    return create_enrollment(enrollment, db)