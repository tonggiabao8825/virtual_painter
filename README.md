# 🎨 Virtual Painter

Chào các bạn! Mình là **BaroDev**. Đây là một dự án Virtual Painter sử dụng Computer Vision để vẽ trong không khí bằng ngón tay. Dự án này được tạo ra trong quá trình mình ôn luyện lại kiến thức CV sau thời gian tập trung vào NLP và GenAI.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)](https://opencv.org)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10+-red.svg)](https://mediapipe.dev)

## ✨ Tính năng chính
- **⚡ Real-time**: Xử lý realtime với độ trễ thấp

## 🚀 Cài đặt nhanh

### Bước 1: Clone repository
```bash
git clone https://github.com/tonggiabao8825/virtual_painter.git
cd virtual_painter
```

### Bước 2: Tạo môi trường ảo (khuyến nghị)
```bash
python3 -m venv env
source env/bin/activate  # Linux/Mac
# hoặc
env\Scripts\activate     # Windows
```

### Bước 3: Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Bước 4: Tạo ảnh trái tim
```bash
python create_heart.py
```

### Bước 5: Chạy ứng dụng
```bash
python virtual_painter.py
```

**Hoặc sử dụng script tự động:**
```bash
chmod +x setup.sh
./setup.sh
```

## 🎮 Cách sử dụng

1. **Chuẩn bị**: Đảm bảo webcam hoạt động và có đủ ánh sáng
2. **Vẽ**: Duỗi thẳng ngón trỏ, cong các ngón khác để bắt đầu vẽ
3. **Dừng vẽ**: Cong ngón trỏ hoặc duỗi nhiều ngón cùng lúc
4. **Trái tim đặc biệt**: Vẽ hình trái tim khép kín để kích hoạt hiệu ứng
5. **Điều khiển**: 
   - `C`: Xóa bảng vẽ
   - `Q`: Thoát ứng dụng

## 🛠️ Công nghệ sử dụng

- **OpenCV**: Xử lý hình ảnh và video
- **MediaPipe**: Nhận dạng bàn tay real-time
- **NumPy**: Xử lý mảng và tính toán
- **Pillow**: Tạo và xử lý ảnh
- **Python**: Ngôn ngữ lập trình chính

## 📁 Cấu trúc dự án

```
virtual-painter/
├── virtual_painter.py      # File chính của ứng dụng
├── create_heart.py         # Tạo ảnh trái tim toán học
├── requirements.txt        # Dependencies
├── setup.sh               # Script cài đặt tự động
├── RUN_GUIDE.md           # Hướng dẫn chi tiết
├── config/                # Cấu hình ứng dụng
├── utils/                 # Modules tiện ích
├── assets/                # Tài nguyên (ảnh, icon)
└── README.md              # File này
```

## 🔧 Tùy chỉnh

Chỉnh sửa file `config/settings.py` để tùy chỉnh:
- Độ nhạy phát hiện bàn tay
- Màu sắc và độ dày nét vẽ
- Kích thước hiệu ứng trái tim
- Thời gian hiển thị hiệu ứng

## 🤝 Đóng góp

Mình rất hoan nghênh mọi đóng góp từ cộng đồng! Các bạn có thể:

1. **Fork** repository này
2. Tạo **feature branch**: `git checkout -b feature/your-feature`
3. **Commit** thay đổi: `git commit -m 'Add your feature'`
4. **Push** lên branch: `git push origin feature/your-feature`
5. Tạo **Pull Request**

## 🚨 Khắc phục sự cố

### Không nhận dạng được bàn tay
- Kiểm tra ánh sáng đủ sáng
- Đảm bảo webcam hoạt động tốt
- Thử điều chỉnh `min_detection_confidence`

### Lỗi webcam
- Kiểm tra webcam không bị ứng dụng khác sử dụng
- Thử thay đổi camera index từ 0 thành 1

### Thiếu dependencies
```bash
pip install opencv-python mediapipe numpy pillow
```

## 🔮 Tương lai

Trong tương lai, mình có kế hoạch:
- 🤖 Tích hợp **GenAI** để nhận dạng nhiều hình dạng hơn
- 🎨 Thêm nhiều **màu sắc** và **brush effects**
- 📱 Phát triển **mobile app**
- 🎯 Thêm **game modes** tương tác
- 🌐 **Web interface** với WebRTC

## 📜 License

Dự án này được phát hành dưới [MIT License](LICENSE).

## 👨‍💻 Tác giả

**BaroDev** - Đam mê AI & Computer Vision
- GitHub: [@tonggiabao8825](https://github.com/tonggiabao8825)

---

⭐ Nếu dự án này hữu ích, hãy cho mình một **star** nhé! ⭐ 


