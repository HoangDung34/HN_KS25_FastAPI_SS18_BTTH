from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from schemas.enrollment import EnrollmentCreate

def create_enrollment(enrollment: EnrollmentCreate, db: Session):
    student = db.query(Student).filter(Student.id == enrollment.student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is not ACTIVE"
        )

    course = db.query(Course).filter(Course.id == enrollment.course_id).first()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Course is CLOSED"
        )

    check = db.query(Enrollment).filter(Enrollment.student_id == enrollment.student_id, Enrollment.course_id == enrollment.course_id).first()

    if check:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled"
        )

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment