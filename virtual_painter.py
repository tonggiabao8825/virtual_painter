import cv2
import numpy as np
import mediapipe as mp
import math

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

ret, frame = cap.read()
if not ret:
    print("Không thể truy cập webcam.")
    exit()
drawing_canvas = np.zeros(frame.shape, np.uint8)

draw_points = []

heart_img = cv2.imread('heart.png', -1)
show_heart = False
heart_alpha = 0.0

def is_heart_shape(points, frame_width, frame_height):
    if len(points) < 50:
        return False
    
    start_point = points[0]
    end_point = points[-1]
    
    distance = math.sqrt((start_point[0] - end_point[0])**2 + (start_point[1] - end_point[1])**2)
    
    if distance < 40:
        print("Phát hiện hình khép kín, có thể là trái tim!")
        return True
    return False

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb_frame)

    frame_with_drawing = cv2.add(frame, drawing_canvas)

    if result.multi_hand_landmarks:
        # Xử lý tất cả các bàn tay được phát hiện
        for hand_landmarks in result.multi_hand_landmarks:
            landmarks = hand_landmarks.landmark

            index_finger_tip = (int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_TIP].x * w),
                                int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_TIP].y * h))
            index_finger_pip = (int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_PIP].x * w),
                                int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_PIP].y * h))
            middle_finger_tip = (int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].x * w),
                                 int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y * h))
            middle_finger_pip = (int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].x * w),
                                 int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].y * h))

            # Vẽ vòng tròn tại đầu ngón trỏ
            cv2.circle(frame_with_drawing, index_finger_tip, 10, (255, 0, 0), -1)

            # Kiểm tra ngón trỏ có duỗi thẳng không
            index_extended = index_finger_tip[1] < index_finger_pip[1]
            middle_folded = middle_finger_tip[1] > middle_finger_pip[1]

            # Chế độ vẽ: ngón trỏ duỗi và ngón giữa cong
            if index_extended and middle_folded:
                # Thêm điểm vẽ
                if len(draw_points) == 0 or draw_points[-1] is None:
                    draw_points.append(index_finger_tip)
                
                draw_points.append(index_finger_tip)
                
                # Vẽ đường nối
                if len(draw_points) > 1 and draw_points[-2] is not None:
                    cv2.line(drawing_canvas, draw_points[-2], draw_points[-1], (0, 0, 255), 5)
                
                # Vẽ vòng tròn màu xanh lá để báo hiệu đang vẽ
                cv2.circle(frame_with_drawing, index_finger_tip, 15, (0, 255, 0), 3)

        # Kiểm tra kết thúc nét vẽ khi không có bàn tay nào ở chế độ vẽ
        any_hand_drawing = False
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                landmarks = hand_landmarks.landmark
                index_finger_tip = (int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_TIP].x * w),
                                    int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_TIP].y * h))
                index_finger_pip = (int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_PIP].x * w),
                                    int(landmarks[mp_hands.HandLandmark.INDEX_FINGER_PIP].y * h))
                middle_finger_tip = (int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].x * w),
                                     int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y * h))
                middle_finger_pip = (int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].x * w),
                                     int(landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].y * h))
                
                index_extended = index_finger_tip[1] < index_finger_pip[1]
                middle_folded = middle_finger_tip[1] > middle_finger_pip[1]
                
                if index_extended and middle_folded:
                    any_hand_drawing = True
                    break
        
        # Kết thúc nét vẽ nếu không có tay nào đang vẽ
        if not any_hand_drawing:
            if len(draw_points) > 0:
                if is_heart_shape(draw_points, w, h):
                    show_heart = True
                    heart_alpha = 0.0
                draw_points = []

    if show_heart and heart_img is not None:
        if heart_alpha < 1.0:
            heart_alpha += 0.05
        
        heart_resized = cv2.resize(heart_img, (200, 200))
        
        alpha_channel = heart_resized[:, :, 3] / 255.0 * heart_alpha
        alpha_inv = 1.0 - alpha_channel
        
        y1, y2 = h//2 - 100, h//2 + 100
        x1, x2 = w//2 - 100, w//2 + 100

        for c in range(0, 3):
            frame_with_drawing[y1:y2, x1:x2, c] = (alpha_channel * heart_resized[:, :, c] +
                                                   alpha_inv * frame_with_drawing[y1:y2, x1:x2, c])
        
        if heart_alpha >= 1.0:
            if 'heart_timer' not in locals():
                heart_timer = 0
            heart_timer += 1
            if heart_timer > 50:
                show_heart = False
                drawing_canvas = np.zeros(frame.shape, np.uint8)
                del heart_timer

    cv2.imshow('Virtual Painter - Nhom ngon tay de ve', frame_with_drawing)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    if key == ord('c'):
        drawing_canvas = np.zeros(frame.shape, np.uint8)
        show_heart = False

cap.release()
cv2.destroyAllWindows()
