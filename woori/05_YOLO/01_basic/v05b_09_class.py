from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. 모델 추론
print(model.names)
model(
    "yolo_09_input.jpg",
    save=True,
    classes=[0,2],
    iou=0.7,
)
# - 입력 이미지에서 사람, 자동차만 탐지될 수 있도록 해주세요.
# 0: 'person', 
# 2: 'car'
# 5: 'bus', 
# 9: 'traffic light', 
# 26: 'handbag',