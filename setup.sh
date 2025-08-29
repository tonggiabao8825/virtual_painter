#!/bin/bash

echo "=== VIRTUAL PAINTER SETUP ==="

echo "1. Cài đặt Python packages..."
pip install opencv-python mediapipe numpy pillow

echo "2. Tạo ảnh trái tim..."
python create_heart.py

echo "3. Kiểm tra file heart.png..."
if [ -f "heart.png" ]; then
    echo "✓ File heart.png đã được tạo"
else
    echo "✗ Lỗi: Không thể tạo file heart.png"
    exit 1
fi

echo "4. Setup hoàn tất!"
echo ""
echo "=== CHẠY ỨNG DỤNG ==="
echo "Sử dụng lệnh: python virtual_painter_clean.py"
echo ""
echo "Điều khiển:"
echo "- Duỗi thẳng ngón trỏ để vẽ"
echo "- Cong ngón trỏ để ngừng vẽ"
echo "- Nhấn 'c' để xóa"
echo "- Nhấn 'q' để thoát"
echo "- Vẽ hình trái tim để kích hoạt hiệu ứng!"
