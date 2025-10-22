# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "✅ FastAPI backend is running successfully!"}

@app.post("/Teacher's registration", response_model=schemas.TeacherResponse)
def register_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    db_teacher = crud.create_teacher(db, teacher)
    return db_teacher

@app.post("/Teacher's login")
def login_teacher(credentials: schemas.TeacherLogin, db: Session = Depends(get_db)):
    teacher = crud.authenticate_teacher(db, credentials.name, credentials.password, credentials.grade_handling)
    if not teacher:
        raise HTTPException(status_code=401, detail="Invalid name, grade, or password")
    return {"message": f"Welcome {teacher.name}!", "grade_handling": teacher.grade_handling}
