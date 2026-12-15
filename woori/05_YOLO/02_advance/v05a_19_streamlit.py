from ultralytics import solutions

# 1. Streamlit 추론 인스턴스 생성
app = solutions.Inference(model="yolo11n.pt")

# 2. WEB UI 시작
app.inference()