from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.department import Department
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from schemas.student import StudentDetailResponse

def seed_data(db: Session):
    if db.query(Department).first():
        return

    department1 = Department(name="Information Technology")
    department2 = Department(name="Business")

    db.add_all([department1, department2])
    db.commit()

    student1 = Student(
        full_name="Nguyen Van A",
        status="ACTIVE",
        department_id=department1.id
    )

    student2 = Student(
        full_name="Tran Thi B",
        status="INACTIVE",
        department_id=department2.id
    )

    db.add_all([student1, student2])
    db.commit()

    course1 = Course(name="Python", status="OPEN")

    course2 = Course(name="FastAPI", status="OPEN")

    course3 = Course(name="Java", status="CLOSED")

    db.add_all([course1, course2, course3])
    db.commit()

    enrollment = Enrollment(student_id=student1.id, course_id=course1.id)

    db.add(enrollment)
    db.commit()

def get_student_detail(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    department = student.department

    courses = []

    for enrollment in student.enrollments:
        courses.append(enrollment.course)

    return StudentDetailResponse(
        id=student.id,
        full_name=student.full_name,
        status=student.status,
        department=department,
        courses=courses
    )