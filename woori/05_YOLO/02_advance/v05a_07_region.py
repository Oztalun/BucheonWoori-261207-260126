import cv2
from ultralytics import solutions

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("https://strm1.spatic.go.kr/live/98.stream/chunklist_w532239582.m3u8")


# 2. 구역 좌표 설정
region_points = {
    "region-01" : [(219, 420), (246, 478), (636, 477), (545, 392)],
    "region-02" : [(183, 267), (0, 345), (1, 438), (216, 356), (235, 426), (544, 390), (237, 132)],
    "region-03" : [(235, 411), (540, 390), (224, 124), (187, 280)],
    "region-04" : [(138, 316), (3, 364), (2, 442), (146, 401)],
    "region-05" : [(184, 303), (0, 366), (3, 442), (210, 368)],
    "region-06" : [(529, 359), (638, 462), (638, 344), (564, 329)],
}

# 3. 모델 로드
yolo_region = solutions.RegionCounter(
    model="yolo11n.pt",
    region = region_points,
)

# 4. 프레임 처리
while cap.isOpened:
    success, frame = cap.read()
    # 4-1. 
    if not success:
        print("프레임을 불러오지 못했습니다.")
        break
    
    # 4-1. 프레임 크기 조정
    re_frame = cv2.resize(frame, (640, 480))

    # 4-2. 모델 추론(구역 내 객체 수 계산)
    results = yolo_region(re_frame)
    
    # 4-3. 윈도우 창 생성
    cv2.imshow("REGION", results.plot_im)

    # 4-3. ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break
    

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()