from ultralytics import YOLO
import cv2

# 1. 모델 로드
model = YOLO("yolo11n-cls.pt")
# print(model.names)

# 2. 모델 추론
results = model("05_YOLO/01_basic/test03.jpg")

# 3. 결과 시각화
result_image = results[0].plot()

# 4. 결과 이미지 저장
output_path = "./result_image.jpg"
cv2.imwrite(output_path, result_image)
