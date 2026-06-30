from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Student(BaseModel):
    full_name: str = Field(min_length=3)
    email: str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    age: int = Field(ge=15, le=60)
    phone: str = Field(pattern=r"^(0|\+84)(3|5|7|8|9)[0-9]{8}$")
    course: str = Field(min_length=1)
    note: str = Field(max_length=200)

students = []

@app.post("/students/register")
def create_student(student: Student):
    new_id = max((s['id'] for s in students), default=0) + 1

    new_student = {'id': new_id , **student.dict()}

    students.append(new_student)

    return {
        "status": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": new_student,
    }