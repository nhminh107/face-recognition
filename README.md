# 📸 Hệ thống Nhận diện Khuôn mặt (Face Recognition System)

Hệ thống cung cấp API quản lý đăng ký và nhận diện khuôn mặt người dùng, đi kèm với giao diện người dùng trực quan. Hệ thống sử dụng mô hình Deep Learning để trích xuất đặc trưng khuôn mặt và cơ sở dữ liệu vector để tìm kiếm sự tương đồng một cách nhanh chóng.

## 🚀 Live Demo (Đã triển khai)

- **Giao diện người dùng (Frontend):** [Trải nghiệm ngay tại Hugging Face Spaces](https://huggingface.co/spaces/nhminh107/face-recognition)
- **Tài liệu API (Backend Swagger UI):** [Khám phá API tại Render](https://face-recognition-6241.onrender.com/docs)
- **Backend Root URL:** `https://face-recognition-6241.onrender.com/`

Hiện tại đã triển khai nhưng do giới hạn của Backend (Phiên bản Free) nên ứng dụng chưa chạy được
## ✨ Các tính năng chính

- **Đăng ký khuôn mặt mới:** Chụp ảnh trực tiếp từ camera hoặc tải ảnh lên để lưu trữ thông tin (Mã ID, Tên) và biểu diễn vector của khuôn mặt.
- **Nhận diện khuôn mặt:** So sánh ảnh khuôn mặt đầu vào với dữ liệu đã lưu để xác định danh tính (ID & Tên).
- **Cơ sở dữ liệu Vector siêu tốc:** Tích hợp ChromaDB tăng tốc độ tìm kiếm và đối chiếu khuôn mặt.

## 🛠️ Công nghệ sử dụng

### Backend (API)
- **Framework:** FastAPI
- **Deep Learning / Computer Vision:** `facenet-pytorch` (Trích xuất đặc trưng), Pillow
- **Vector Database:** ChromaDB
- **Server:** Uvicorn

### Frontend (UI)
- **Framework:** Streamlit
- **Giao tiếp API:** `requests`

## 📁 Cấu trúc thư mục

```bash
Face_Recognition/
│
├── api/             # Documentations hoặc tài liệu liên quan 
├── data/            # Thư mục lưu trữ cơ sở dữ liệu vector của ChromaDB
├── scr/             # Mã nguồn chính của Backend
│   ├── API/         # Định nghĩa các API routes (đăng ký, nhận diện)
│   ├── core/        # Các logic cốt lõi (face_detector, recognizer, xử lý với FaceNet)
│   └── utils/       # Định nghĩa các hàm tiện ích
│
├── ui/              # Mã nguồn giao diện Frontend (Streamlit)
│   ├── main_page.py # Trang nhận diện khuôn mặt
│   └── register.py  # Trang đăng ký khuôn mặt mới
│
├── .dockerignore
├── .gitignore
├── Dockerfile       # File để build Docker image
├── main.py          # File khởi chạy FastAPI Backend
└── requirements.txt # Danh sách các thư viện Python cần thiết
```

## ⚙️ Hướng dẫn cài đặt và chạy thử trên máy cá nhân (Local)

### 1. Chạy mã nguồn Python trực tiếp

**Bước 1: Clone kho lưu trữ và cài đặt thư viện**
```bash
# Clone repository này
# git clone <link-repo-cua-ban>
cd Face_Recognition

# Tạo môi trường ảo (khuyến nghị) và kích hoạt nó
python -m venv venv
source venv/bin/activate  # (Với Windows: venv\Scripts\activate)

# Cài đặt các thư viện phụ thuộc
pip install -r requirements.txt
```

**Bước 2: Chạy Backend (FastAPI)**
Mở một terminal mới và chạy:
```bash
uvicorn main:app --reload --host 0.0.0.1 --port 8000
```
Backend sẽ khởi chạy tại `http://127.0.0.1:8000`. Bạn có thể thử nghiệm API trực tiếp tại `http://127.0.0.1:8000/docs`.

**Bước 3: Chạy Frontend (Streamlit)**
Bạn cần đảm bảo `API_URL` trong các file `ui/main_page.py` và `ui/register.py` được trỏ tới `http://localhost:8000`.
Mở một terminal mới và chạy:
```bash
streamlit run ui/main_page.py
```

### 2. Chạy bằng Docker

Bạn cũng có thể dễ dàng chạy ứng dụng (Backend) qua Docker:

```bash
# Build Docker image
docker build -t face-recognition-app .

# Chạy Docker container
docker run -d -p 8000:8000 face-recognition-app
```
(Sau khi Backend chạy, có thể tiếp tục khởi động Frontend qua thư viện Streamlit giống như trên)
