""" 
PHẦN 1: BÁO CÁO PHÂN TÍCH: 
INPUT CỦA BÀI TOÁN LÀ: REQUEST TỪ CLIENT GỬI LÊN SERVER
OUTPUT MONG MUỐN LÀ: DANH SÁCH SINH VIÊN ĐANG HỌC
HOẶC CÓ THỂ LÀ KHÔNG CÓ SINH VIÊN ĐANG HỌC NÀO CẢ !

ĐIỀU KIỆN DÙNG ĐỂ XÁC ĐỊNH SINH VIÊN ĐANG HỌC LÀ DỰA VÀO STATUS CỦA SINH VIÊN

CÁC BƯỚC SỬ LÝ API GET /students/active.
ĐẦU TIÊN TA SẼ TẠO DECORATION ĐỂ CÓ THỂ LẤY PHƯƠNG THỨC HTTP LÀ GET 
VỚI endpoint LÀ "/students/active."
SAU ĐÓ TA SẼ CÓ HÀM ĐỂ CÓ THẤY LẤY RA NHỮNG SINH VIÊN ĐANG HỌC 
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_the_active_student():
    result = [
            {
                "id": student.get("id"),
                "name": student.get("name"),
                "status": student.get("status")
            }
        for student in students if student.get("status") == "active"] or []
    result_title = "Danh sách sinh viên đang học" if result else "Không có sinh viên đang học"
    return {
        "Title": result_title,
        "data": result
    }