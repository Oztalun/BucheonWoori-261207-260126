from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n-pt")

# 2. 모델 추론
model("C:\Users\Woori\Desktop\woori\05_YOLO\01_basic\city.jpg", save=True)
