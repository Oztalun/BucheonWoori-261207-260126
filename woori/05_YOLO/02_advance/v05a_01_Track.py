from ultralytics import YOLO
import cv2

# 1. 영상 경로 설정
cap = cv2.VideoCapture("https://stream6.bcits.go.kr/bucheon/TM138TC10P.stream/chunklist_w685567983.m3u8")

# 2. 모델 로드
model = YOLO("yolo11n.pt")

# 결과 화면 조절 (창은 반복문 밖에서 한 번만 생성)
cv2.namedWindow("YOLO_TRACK", cv2.WINDOW_NORMAL)

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패 . . .")
        break

    # 객체 추적 수행
    results = model.track(frame, persist=True, conf=0.4)
    # persist=True => 이전 프레임 정보 유지

    # 추적 결과 시각화
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO_TRACK", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()