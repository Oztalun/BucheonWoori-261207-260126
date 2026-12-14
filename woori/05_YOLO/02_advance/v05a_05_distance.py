import cv2
from ultralytics import solutions


# 1. 비디오 경로 설정
# cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("people_distance.mp4")

# 2. 모델 로드
distance = solutions.DistanceCalculation(
    model="yolo11n.pt",
    # classes = [0],/
)


# 3. 윈도우 창 설정

cv2.namedWindow("DISTANCE", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("DISTANCE", distance. mouse_event_for_distance)


# 4. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패 . . .")
        break
    # 좌클릭으로 타겟 설정, 우클릭으로 타겟 해제
    results = distance(frame)
    cv2.imshow("DISTANCE", results.plot_im)
    
    # 3-3. ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break
    

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()
