# app/schemas.py
from pydantic import BaseModel

class TeacherBase(BaseModel):
    name: str
    age: int
    gender: str
    section: str
    grade_handling: str
    contact_number: str
    address: str

class TeacherCreate(TeacherBase):
    password: str

class TeacherLogin(BaseModel):
    name: str
    password: str
    grade_handling: str

class TeacherResponse(TeacherBase):
    id: int

    class Config:
        from_attributes = True  # (instead of orm_mode)
