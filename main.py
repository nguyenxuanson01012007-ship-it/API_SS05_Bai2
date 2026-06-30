"""
Test case 1

Dữ liệu gửi lên:
    student_id = "SV001"
    course_id = 1
Kết quả hiện tại:
    API vẫn tạo thêm bản ghi đăng ký mới.
Kết quả đúng mong muốn:
    API phải báo lỗi vì học viên SV001 đã đăng ký khóa học có course_id = 1.
Lỗi phát hiện:
    Hệ thống không kiểm tra đăng ký trùng.

Test case 2

Dữ liệu gửi lên:
    student_id = "SV002"
    course_id = 1
Kết quả hiện tại:
    API vẫn tạo thêm bản ghi đăng ký mới.
Kết quả đúng mong muốn:
    API phải báo lỗi vì học viên SV002 đã đăng ký khóa học có course_id = 1.
Lỗi phát hiện:
    Hệ thống không kiểm tra đăng ký trùng, dẫn đến dữ liệu bị trùng lặp.
"""


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

@app.post("/enrollments", status_code=201)
def create_enrollment(enrollment: EnrollmentCreate):
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Student has already enrolled in this course"
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }