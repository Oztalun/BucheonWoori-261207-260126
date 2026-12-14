import cv2
from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. stream url 설정
stream_url = "https://strm2.spatic.go.kr/live/216.stream/chunklist_w1908605912.m3u8"
cap = cv2.VideoCapture(stream_url)

# 3. 실시간 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("웹캠 읽기 실패")
        break
    
    # 3-1. YOLO 추론
    results = model(frame)
    # 3-2. 탐지 결과
    annotated_frame = results[0].plot()
    # 3-3. 표시할 값
    count = len(results[0].boxes)
    # 탐지되는 객체 수에 따라서 STATUS, color 변경되도록 
    if count < 3:
        status = "safe"
        color = (255, 255, 0)
    elif count < 6:
        status = "safe"
        color = (100, 255, 0)
    elif count < 9:
        status = "warning"
        color = (0, 80, 255)
    else :
        status = "danger"
        color = (0, 0, 255)
    
    # 3-4. 탐지 객체 내용 표시 
    cv2.putText(
        annotated_frame,                    # 글자를 그릴 영상
        f"Detected : {count}, {status}",  # 출력할 문자열
        (10,30),                            # 글자 좌측 지작 좌표
        cv2.FONT_HERSHEY_SIMPLEX,           # 폰트 스타일
        1,                                  # 폰트 크기
        color,                              # 글자 색상
        1,                                  # 글자 두께
    )
    
    # 3-5. 윈도우 창 출력
    cv2.imshow("CCTV YOLO PUTTEXT", annotated_frame)
    
    # 3-6. 'q'키를 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q 키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()