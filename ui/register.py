import streamlit as st
import requests

st.set_page_config(page_title="Hệ thống Nhận diện Khuôn mặt", page_icon="📸", layout="centered")

API_URL = "http://localhost:8000"

st.title("📸 Đăng ký Khuôn mặt Nhân viên")
st.markdown("Vui lòng điền thông tin và cung cấp ảnh để đăng ký.")

# --- PHẦN 1: NHẬP THÔNG TIN ---
col1, col2 = st.columns(2)
with col1:
    emp_id = st.text_input("Mã (Ví dụ: 24120381)")
with col2:
    emp_name = st.text_input("Họ và Tên (Ví dụ: Ngô Hoàng Minh)")

st.divider()

# --- PHẦN 2: LỰA CHỌN NGUỒN ẢNH ---
st.subheader("🖼️ Cung cấp ảnh khuôn mặt")
# Tạo 2 tab để người dùng chọn cách đưa ảnh vào
tab_camera, tab_upload = st.tabs(["📷 Chụp ảnh trực tiếp", "📁 Tải ảnh từ máy tính"])

image_to_process = None

with tab_camera:
    camera_image = st.camera_input("Nhìn thẳng vào camera")
    if camera_image:
        image_to_process = camera_image

with tab_upload:
    uploaded_file = st.file_uploader("Chọn file ảnh (jpg, png, jpeg)", type=['jpg', 'png', 'jpeg'])
    if uploaded_file:
        image_to_process = uploaded_file
        # Hiển thị ảnh vừa upload để user xác nhận
        st.image(uploaded_file, caption="Ảnh đã tải lên", width=300)

st.divider()

# --- PHẦN 3: GỬI DỮ LIỆU LÊN API ---
if st.button("🚀 Đăng ký khuôn mặt", use_container_width=True, type="primary"):
    if not emp_id or not emp_name:
        st.warning("⚠️ Vui lòng nhập đầy đủ Mã và Họ Tên!")
    elif image_to_process is None:
        st.warning("⚠️ Vui lòng cung cấp ảnh (chụp hoặc upload)!")
    else:
        with st.spinner("Đang gửi dữ liệu lên Server xử lý..."):
            try:
                # Cả camera_input và file_uploader đều có method .getvalue() để lấy byte ảnh
                image_bytes = image_to_process.getvalue()

                files = {
                    "file": ("face_image.jpg", image_bytes, "image/jpeg")
                }

                params = {
                    "id": emp_id,
                    "name": emp_name
                }

                response = requests.post(f"{API_URL}/create-face", params=params, files=files)

                if response.status_code == 200:
                    data = response.json()
                    st.success(f"✅ Đăng ký thành công cho: {data.get('name', emp_name)}")
                    st.balloons()
                else:
                    st.error(f"❌ Lỗi từ Server: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("🔌 Không thể kết nối tới Server! Hãy kiểm tra Docker.")
            except Exception as e:
                st.error(f"⚠️ Lỗi: {e}")