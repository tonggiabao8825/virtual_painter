
"""Phan nay su dung AI de tao, nen co the chua duoc toi uu. 
Ban co the dung PIL de hien thi truc tiep mot anh PNG da duoc giam chieu len frame
"""
from PIL import Image, ImageDraw
import math

def create_perfect_heart():
    size = 400  # Tăng kích thước để có độ phân giải cao hơn
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))  # Nền trong suốt hoàn toàn
    
    # Tạo danh sách các điểm của trái tim theo công thức toán học
    heart_points = []
    
    # Công thức trái tim: x = 16sin³(t), y = 13cos(t) - 5cos(2t) - 2cos(3t) - cos(4t)
    for i in range(360):
        t = math.radians(i)
        
        # Tính tọa độ theo công thức trái tim
        x = 16 * (math.sin(t) ** 3)
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        
        # Chuyển đổi tọa độ và scale để fit vào ảnh
        scale = 8  # Tăng kích thước trái tim
        x_pixel = int(size/2 + x * scale)
        y_pixel = int(size/2 - y * scale)  # Đảo ngược trục y
        
        # Đảm bảo tọa độ nằm trong giới hạn ảnh
        if 0 <= x_pixel < size and 0 <= y_pixel < size:
            heart_points.append((x_pixel, y_pixel))
    
    # Vẽ trái tim bằng cách fill polygon
    if len(heart_points) > 3:
        draw = ImageDraw.Draw(img)
        # Màu đỏ đậm đẹp
        heart_color = (220, 20, 60, 255)  # Crimson color với alpha hoàn toàn
        draw.polygon(heart_points, fill=heart_color, outline=heart_color)
        
        # Thêm một lớp viền mượt mà
        for i in range(len(heart_points)-1):
            draw.line([heart_points[i], heart_points[i+1]], fill=heart_color, width=3)
    
    return img

# Tạo và lưu trái tim hoàn hảo
heart_img = create_perfect_heart()
heart_img.save('heart.png')
print('Đã tạo trái tim hoàn hảo với công thức toán học!')
