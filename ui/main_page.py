import streamlit as st
import requests


st.set_page_config(page_title="Hệ thống Nhận diện Khuôn mặt", page_icon="📸", layout="centered")

API_URL = "http://localhost:8000"

st.title("📸 Nhận diện khuôn mặt")
st.markdown("Chụp 1 tấm hình để bắt đầu nhận diện")

st.subheader("🖼️ Cung cấp ảnh khuôn mặt")

image_to_process = None

img_capture = st.camera_input("Nhìn thẳng vào camera")

if img_capture:
    image_to_process = img_capture

st.divider()

if st.button("🚀 Nhận diện khuôn mặt", use_container_width=True, type="primary"):
    files = {
        "file": ("image.jpg", image_to_process.getvalue(), "image/jpeg")
    }

    res = requests.post(f"{API_URL}/verify", files=files)

    if res.status_code == 200:
        data = res.json()

        emp_id = data["id"]
        emp_name = data["name"]

        st.success(f"Xin chào {emp_id}")
        st.balloons()
    else:
        st.error(f"⚠️ Lỗi: ")