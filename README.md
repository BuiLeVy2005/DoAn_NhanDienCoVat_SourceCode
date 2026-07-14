# Đồ Án Nhận Diện Cổ Vật

## Hướng dẫn Setup & Train (dành cho người giữ file dữ liệu tải từ Roboflow):

**Bước 1:** Clone repo này về máy và cài đặt thư viện bằng lệnh:
```bash
pip install -r requirements.txt
```

**Bước 2:** Xử lý dữ liệu: Giải nén file `.zip` (định dạng YOLO26) tải từ Roboflow. Copy toàn bộ thư mục `train`, `valid`, `test` và file `data.yaml` dán đè vào thư mục chứa source code này.

**Bước 3:** Chạy mô hình: Mở Terminal tại thư mục hiện tại và gõ lệnh:
```bash
python train.py
```
