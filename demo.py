from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional


app = FastAPI()

# path parameter
@app.get("/student/{student_id}")

def get_student(student_id: int):
    return f"ID cua sinh vien vua lay la {student_id}"


# query parameter 
@app.get("/students")
def get_students(
    current_page: int, # tham số bắt buộc
    course: str = None, # tham số tùy chọn
    limit: int = 10,
    skip: int = 0
):
    return{
        "current_page": current_page, 
        "course": course,
        "limit": limit,
        "skip": skip
    }

# định nghĩa dữ liệu đầu vào bằng cách kế thừa Basemodel cyar pydantic
class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(gt=1, lt=100, description="Đội tuổi không hợp lệ")
    score: float 
    email: Optional[str] = None # trường tùy chọn, nếu không truyền giá trị vào thì mặc định là none
    
# cách 2: truyền dữ liệu bằng json body
@app.post("/students")
def create_student(student: StudentCreate):
    # Đối tượng student lúc này đã được valuedate và parse tự thành dữ liệu của py
    return{
        "status": "success",
        "message": "Tạo sinh viên thành công",
        "data": student
    }


# uvicorn demo:app --reload
# nguyên tắc: dùng path để định danh, query để lọc, và body để gửi dữ liệu phức tạp