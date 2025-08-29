# Cấu hình cho Virtual Painter

# Cấu hình MediaPipe Hands
HAND_DETECTION_CONFIDENCE = 0.7
HAND_TRACKING_CONFIDENCE = 0.7

# Cấu hình webcam
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Cấu hình vẽ
DRAWING_COLOR = (0, 0, 255)  # Màu đỏ (BGR)
DRAWING_THICKNESS = 5
FINGER_CIRCLE_RADIUS = 10
FINGER_CIRCLE_COLOR = (255, 0, 0)  # Màu xanh dương (BGR)

# Cấu hình nhận dạng cử chỉ
PINCH_DISTANCE_THRESHOLD = 30  # Khoảng cách để kích hoạt chế độ vẽ
MIN_SHAPE_POINTS = 50  # Số điểm tối thiểu để coi là một hình dạng
HEART_DETECTION_DISTANCE = 40  # Ngưỡng khoảng cách để nhận dạng hình khép kín

# Cấu hình hiệu ứng trái tim
HEART_IMAGE_PATH = "assets/heart.png"
HEART_SIZE = (200, 200)
HEART_FADE_SPEED = 0.05
HEART_DISPLAY_DURATION = 50  # Số frame hiển thị trái tim

# Cấu hình phím điều khiển
KEY_QUIT = ord('q')
KEY_CLEAR = ord('c')

# Cấu hình hiển thị
WINDOW_TITLE = "Virtual Painter - Nhom ngon tay de ve"
