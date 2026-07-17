from fastapi import FastAPI
from database import Base, engine
import models
from routers.student_router import router as student_router
from routers.enrollment_router import router as enrollment_router
from services.student_service import seed_data
from database import SessionLocal

Base.metadata.create_all(bind=engine)

db = SessionLocal()
seed_data(db)
db.close()

app = FastAPI()

app.include_router(student_router)
app.include_router(enrollment_router)