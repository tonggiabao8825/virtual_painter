"""
Tiện ích vẽ cho Virtual Painter
"""
import cv2
import numpy as np
from typing import List, Tuple, Optional

class DrawingUtils:
    def __init__(self):
        """Khởi tạo tiện ích vẽ"""
        self.drawing_canvas = None
        self.frame_shape = None
    
    def initialize_canvas(self, frame_shape):
        """
        Khởi tạo canvas vẽ
        
        Args:
            frame_shape: Kích thước khung hình (height, width, channels)
        """
        self.frame_shape = frame_shape
        self.drawing_canvas = np.zeros(frame_shape, np.uint8)
    
    def clear_canvas(self):
        """Xóa toàn bộ canvas"""
        if self.drawing_canvas is not None:
            self.drawing_canvas.fill(0)
    
    def draw_line(self, point1: Tuple[int, int], point2: Tuple[int, int], 
                  color: Tuple[int, int, int] = (0, 0, 255), thickness: int = 5):
        """
        Vẽ đường thẳng trên canvas
        
        Args:
            point1: Điểm bắt đầu (x, y)
            point2: Điểm kết thúc (x, y)
            color: Màu sắc (B, G, R)
            thickness: Độ dày đường vẽ
        """
        if self.drawing_canvas is not None:
            cv2.line(self.drawing_canvas, point1, point2, color, thickness)
    
    def draw_points_sequence(self, points: List[Tuple[int, int]], 
                           color: Tuple[int, int, int] = (0, 0, 255), thickness: int = 5):
        """
        Vẽ chuỗi điểm liên kết với nhau
        
        Args:
            points: Danh sách các điểm (x, y)
            color: Màu sắc (B, G, R)
            thickness: Độ dày đường vẽ
        """
        if len(points) < 2 or self.drawing_canvas is None:
            return
        
        for i in range(1, len(points)):
            if points[i-1] is not None and points[i] is not None:
                cv2.line(self.drawing_canvas, points[i-1], points[i], color, thickness)
    
    def add_canvas_to_frame(self, frame):
        """
        Thêm canvas vào khung hình
        
        Args:
            frame: Khung hình gốc
            
        Returns:
            Khung hình với canvas được thêm vào
        """
        if self.drawing_canvas is not None:
            return cv2.add(frame, self.drawing_canvas)
        return frame
    
    def draw_text(self, frame, text: str, position: Tuple[int, int], 
                  font=cv2.FONT_HERSHEY_SIMPLEX, font_scale: float = 1, 
                  color: Tuple[int, int, int] = (255, 255, 255), thickness: int = 2):
        """
        Vẽ text lên khung hình
        
        Args:
            frame: Khung hình để vẽ
            text: Nội dung text
            position: Vị trí (x, y)
            font: Font chữ
            font_scale: Kích thước font
            color: Màu chữ (B, G, R)
            thickness: Độ dày chữ
        """
        cv2.putText(frame, text, position, font, font_scale, color, thickness)
    
    def draw_instructions(self, frame):
        """
        Vẽ hướng dẫn sử dụng lên khung hình
        
        Args:
            frame: Khung hình để vẽ
        """
        instructions = [
            "Chum ngon tro va ngon cai de ve",
            "Nha 'c' de xoa, 'q' de thoat",
            "Ve hinh trai tim de kich hoat hieu ung!"
        ]
        
        y_offset = 30
        for i, instruction in enumerate(instructions):
            self.draw_text(frame, instruction, (10, y_offset + i * 25), 
                          font_scale=0.6, color=(255, 255, 255), thickness=1)

class HeartEffect:
    def __init__(self, heart_image_path: str):
        """
        Khởi tạo hiệu ứng trái tim
        
        Args:
            heart_image_path: Đường dẫn đến file ảnh trái tim
        """
        self.heart_img = cv2.imread(heart_image_path, -1)
        self.show_heart = False
        self.heart_alpha = 0.0
        self.heart_timer = 0
        self.fade_speed = 0.05
        self.display_duration = 50
        self.heart_size = (200, 200)
    
    def activate(self):
        """Kích hoạt hiệu ứng trái tim"""
        self.show_heart = True
        self.heart_alpha = 0.0
        self.heart_timer = 0
    
    def update_and_draw(self, frame):
        """
        Cập nhật và vẽ hiệu ứng trái tim
        
        Args:
            frame: Khung hình để vẽ
            
        Returns:
            Tuple (frame_with_heart, should_clear_canvas)
        """
        if not self.show_heart or self.heart_img is None:
            return frame, False
        
        h, w = frame.shape[:2]
        should_clear_canvas = False
        
        # Fade-in effect
        if self.heart_alpha < 1.0:
            self.heart_alpha += self.fade_speed
        
        # Resize heart image
        heart_resized = cv2.resize(self.heart_img, self.heart_size)
        
        # Get alpha channel (transparency)
        if heart_resized.shape[2] == 4:  # RGBA image
            alpha_channel = heart_resized[:, :, 3] / 255.0 * self.heart_alpha
            alpha_inv = 1.0 - alpha_channel
            
            # Position to display heart (center of screen)
            y1, y2 = h//2 - self.heart_size[1]//2, h//2 + self.heart_size[1]//2
            x1, x2 = w//2 - self.heart_size[0]//2, w//2 + self.heart_size[0]//2
            
            # Ensure coordinates are within frame bounds
            y1, y2 = max(0, y1), min(h, y2)
            x1, x2 = max(0, x1), min(w, x2)
            
            # Adjust heart_resized size if needed
            heart_h, heart_w = y2 - y1, x2 - x1
            if heart_h > 0 and heart_w > 0:
                heart_resized = cv2.resize(heart_resized, (heart_w, heart_h))
                alpha_channel = heart_resized[:, :, 3] / 255.0 * self.heart_alpha
                alpha_inv = 1.0 - alpha_channel
                
                # Blend heart image into frame
                for c in range(0, 3):
                    frame[y1:y2, x1:x2, c] = (alpha_channel * heart_resized[:, :, c] +
                                             alpha_inv * frame[y1:y2, x1:x2, c])
        
        # Timer to keep heart displayed and then clear
        if self.heart_alpha >= 1.0:
            self.heart_timer += 1
            if self.heart_timer > self.display_duration:
                self.show_heart = False
                should_clear_canvas = True
                self.heart_timer = 0
        
        return frame, should_clear_canvas
