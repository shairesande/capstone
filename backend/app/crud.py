# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from .auth import get_password_hash, verify_password

def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    hashed_pw = get_password_hash(teacher.password)
    db_teacher = models.Teacher(
        name=teacher.name,
        age=teacher.age,
        gender=teacher.gender,
        section=teacher.section,
        grade_handling=teacher.grade_handling,
        contact_number=teacher.contact_number,
        address=teacher.address,
        password=hashed_pw
    )
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher

def authenticate_teacher(db: Session, name: str, password: str, grade_handling: str):
    teacher = db.query(models.Teacher).filter(
        models.Teacher.name == name,
        models.Teacher.grade_handling == grade_handling
    ).first()
    if not teacher:
        return None
    if not verify_password(password, teacher.password):
        return None
    return teacher
