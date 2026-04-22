from fastapi import FastAPI
from scr.API.routes import router
from fastapi.middleware.cors import CORSMiddleware
# Khởi tạo ứng dụng chính
app = FastAPI(
    title="Hệ thống Nhận diện Khuôn mặt",
    description="API quản lý đăng ký và nhận diện",
    version="1.0"
)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gắn toàn bộ các API (@router.post) vào ứng dụng chính
app.include_router(router)


# Thêm một cổng phụ ở trang chủ để kiểm tra Server có đang "sống" không
@app.get("/")
async def root():
    return {"message": "Server đang chạy thành công! Hãy truy cập http://127.0.0.1:8000/docs để test."}
