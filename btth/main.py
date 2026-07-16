from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import (
    StudentDetailResponse,
    EnrollmentCreate,
    EnrollmentResponse
)
from service import (
    seed_data_service,
    get_student_detail_service,
    create_enrollment_service
)



Base.metadata.create_all(bind=engine)

app = FastAPI()



@app.post("/seed")
def seed_data(db: Session = Depends(get_db)):
    return seed_data_service(db)



@app.get("/students/{student_id}",response_model=StudentDetailResponse)
def get_student_detail(student_id: int,db: Session = Depends(get_db)):
    return get_student_detail_service(student_id,db)



@app.post("/enrollments",response_model=EnrollmentResponse,status_code=status.HTTP_201_CREATED)

def create_enrollment(data: EnrollmentCreate,db: Session = Depends(get_db)):
    return create_enrollment_service(data,db)