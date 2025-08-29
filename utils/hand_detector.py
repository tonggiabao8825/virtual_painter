"""
Module nhận dạng bàn tay sử dụng MediaPipe
"""
import cv2
import mediapipe as mp
import math
from typing import Tuple, Optional, List

class HandDetector:
    def __init__(self, min_detection_confidence=0.7, min_tracking_confidence=0.7):
        """
        Khởi tạo detector bàn tay
        
        Args:
            min_detection_confidence: Độ tin cậy tối thiểu để phát hiện bàn tay
            min_tracking_confidence: Độ tin cậy tối thiểu để theo dõi bàn tay
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.mp_drawing = mp.solutions.drawing_utils
    
    def detect_hands(self, frame):
        """
        Phát hiện bàn tay trong khung hình
        
        Args:
            frame: Khung hình đầu vào
            
        Returns:
            Kết quả phát hiện bàn tay từ MediaPipe
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return self.hands.process(rgb_frame)
    
    def get_finger_positions(self, landmarks, frame_width, frame_height) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        """
        Lấy vị trí đầu ngón trỏ và ngón cái
        
        Args:
            landmarks: Các điểm mốc của bàn tay
            frame_width: Chiều rộng khung hình
            frame_height: Chiều cao khung hình
            
        Returns:
            Tuple chứa tọa độ (x, y) của đầu ngón trỏ và ngón cái
        """
        index_finger_tip = (
            int(landmarks[self.mp_hands.HandLandmark.INDEX_FINGER_TIP].x * frame_width),
            int(landmarks[self.mp_hands.HandLandmark.INDEX_FINGER_TIP].y * frame_height)
        )
        
        thumb_tip = (
            int(landmarks[self.mp_hands.HandLandmark.THUMB_TIP].x * frame_width),
            int(landmarks[self.mp_hands.HandLandmark.THUMB_TIP].y * frame_height)
        )
        
        return index_finger_tip, thumb_tip
    
    def calculate_distance(self, point1: Tuple[int, int], point2: Tuple[int, int]) -> float:
        """
        Tính khoảng cách Euclidean giữa hai điểm
        
        Args:
            point1: Điểm thứ nhất (x, y)
            point2: Điểm thứ hai (x, y)
            
        Returns:
            Khoảng cách giữa hai điểm
        """
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def is_pinching(self, index_tip: Tuple[int, int], thumb_tip: Tuple[int, int], threshold: float = 30) -> bool:
        """
        Kiểm tra xem có đang chụm ngón tay không
        
        Args:
            index_tip: Vị trí đầu ngón trỏ
            thumb_tip: Vị trí đầu ngón cái
            threshold: Ngưỡng khoảng cách để coi là chụm
            
        Returns:
            True nếu đang chụm, False nếu không
        """
        distance = self.calculate_distance(index_tip, thumb_tip)
        return distance < threshold
    
    def draw_finger_tips(self, frame, index_tip: Tuple[int, int], thumb_tip: Tuple[int, int], 
                        color=(255, 0, 0), radius=10):
        """
        Vẽ vòng tròn tại đầu ngón tay
        
        Args:
            frame: Khung hình để vẽ
            index_tip: Vị trí đầu ngón trỏ
            thumb_tip: Vị trí đầu ngón cái
            color: Màu của vòng tròn (BGR)
            radius: Bán kính vòng tròn
        """
        cv2.circle(frame, index_tip, radius, color, -1)
        cv2.circle(frame, thumb_tip, radius, color, -1)
    
    def draw_landmarks(self, frame, landmarks):
        """
        Vẽ các điểm mốc của bàn tay lên khung hình
        
        Args:
            frame: Khung hình để vẽ
            landmarks: Các điểm mốc của bàn tay
        """
        self.mp_drawing.draw_landmarks(frame, landmarks, self.mp_hands.HAND_CONNECTIONS)
