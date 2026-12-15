import cv2
from ultralytics import solutions

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("https://strm1.spatic.go.kr/live/98.stream/chunklist_w532239582.m3u8")

# 2. 모델 로드
yolo_speed = solutions.SpeedEstimator(
    model = "yolo11n.pt",
    classes = [2],
    line_width = 1,
    meter_per_pixel = 0.1,
    max_speed = 120,
)

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임을 불러오지 못했습니다.")
        break
    
    # 3-1. 모델 추론
    results = yolo_speed(frame)
    
    # 3-2. 윈도우 창 생성
    cv2.imshow("SPEED", results.plot_im)
    
    # 3-3. ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()