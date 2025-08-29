"""
Module nhận dạng hình dạng
"""
import math
from typing import List, Tuple

class ShapeDetector:
    def __init__(self):
        """Khởi tạo detector hình dạng"""
        pass
    
    def is_heart_shape(self, points: List[Tuple[int, int]], frame_width: int, frame_height: int) -> bool:
        """
        Kiểm tra xem danh sách điểm có tạo thành hình trái tim không
        
        Đây là phiên bản đơn giản, chỉ kiểm tra:
        - Có đủ số điểm
        - Điểm cuối gần điểm đầu (hình khép kín)
        
        Args:
            points: Danh sách các điểm (x, y)
            frame_width: Chiều rộng khung hình
            frame_height: Chiều cao khung hình
            
        Returns:
            True nếu có thể là hình trái tim, False nếu không
        """
        if len(points) < 50:  # Cần ít nhất 50 điểm để coi là một hình dạng
            return False
        
        # Loại bỏ các điểm None
        valid_points = [p for p in points if p is not None]
        if len(valid_points) < 50:
            return False
        
        start_point = valid_points[0]
        end_point = valid_points[-1]
        
        distance = math.sqrt((start_point[0] - end_point[0])**2 + (start_point[1] - end_point[1])**2)
        
        # Nếu điểm cuối gần điểm bắt đầu, có thể là một hình khép kín
        if distance < 40:  # Ngưỡng khoảng cách
            print("Phát hiện hình khép kín, có thể là trái tim!")
            return True
        return False
    
    def is_circle_shape(self, points: List[Tuple[int, int]], tolerance: float = 0.2) -> bool:
        """
        Kiểm tra xem danh sách điểm có tạo thành hình tròn không
        
        Args:
            points: Danh sách các điểm (x, y)
            tolerance: Độ chấp nhận sai số
            
        Returns:
            True nếu có thể là hình tròn, False nếu không
        """
        if len(points) < 20:
            return False
        
        valid_points = [p for p in points if p is not None]
        if len(valid_points) < 20:
            return False
        
        # Tính tâm và bán kính trung bình
        center_x = sum(p[0] for p in valid_points) / len(valid_points)
        center_y = sum(p[1] for p in valid_points) / len(valid_points)
        center = (center_x, center_y)
        
        # Tính bán kính trung bình
        distances = [math.sqrt((p[0] - center_x)**2 + (p[1] - center_y)**2) for p in valid_points]
        avg_radius = sum(distances) / len(distances)
        
        # Kiểm tra độ lệch chuẩn
        variance = sum((d - avg_radius)**2 for d in distances) / len(distances)
        std_dev = math.sqrt(variance)
        
        # Nếu độ lệch chuẩn nhỏ so với bán kính trung bình, có thể là hình tròn
        return (std_dev / avg_radius) < tolerance
    
    def is_rectangle_shape(self, points: List[Tuple[int, int]], tolerance: float = 0.1) -> bool:
        """
        Kiểm tra xem danh sách điểm có tạo thành hình chữ nhật không
        
        Args:
            points: Danh sách các điểm (x, y)
            tolerance: Độ chấp nhận sai số
            
        Returns:
            True nếu có thể là hình chữ nhật, False nếu không
        """
        if len(points) < 20:
            return False
        
        valid_points = [p for p in points if p is not None]
        if len(valid_points) < 20:
            return False
        
        # Tìm các điểm góc (min/max x, y)
        min_x = min(p[0] for p in valid_points)
        max_x = max(p[0] for p in valid_points)
        min_y = min(p[1] for p in valid_points)
        max_y = max(p[1] for p in valid_points)
        
        # Ước tính 4 góc của hình chữ nhật
        corners = [(min_x, min_y), (max_x, min_y), (max_x, max_y), (min_x, max_y)]
        
        # Kiểm tra xem có bao nhiêu điểm gần các cạnh của hình chữ nhật
        near_edges = 0
        threshold = 20  # Khoảng cách tối đa từ điểm đến cạnh
        
        for point in valid_points:
            x, y = point
            # Kiểm tra khoảng cách đến các cạnh
            dist_to_edges = [
                abs(x - min_x),  # Cạnh trái
                abs(x - max_x),  # Cạnh phải
                abs(y - min_y),  # Cạnh trên
                abs(y - max_y)   # Cạnh dưới
            ]
            
            if min(dist_to_edges) < threshold:
                near_edges += 1
        
        # Nếu đủ nhiều điểm gần các cạnh, có thể là hình chữ nhật
        return (near_edges / len(valid_points)) > tolerance
    
    def detect_shape(self, points: List[Tuple[int, int]], frame_width: int, frame_height: int) -> str:
        """
        Nhận dạng hình dạng từ danh sách điểm
        
        Args:
            points: Danh sách các điểm (x, y)
            frame_width: Chiều rộng khung hình
            frame_height: Chiều cao khung hình
            
        Returns:
            Tên hình dạng được nhận dạng ('heart', 'circle', 'rectangle', 'unknown')
        """
        if self.is_heart_shape(points, frame_width, frame_height):
            return 'heart'
        elif self.is_circle_shape(points):
            return 'circle'
        elif self.is_rectangle_shape(points):
            return 'rectangle'
        else:
            return 'unknown'
