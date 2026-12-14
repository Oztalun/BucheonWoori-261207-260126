# from ultralytics import YOLO

# # 1. 모델 로드
# model = YOLO("yolo11n.pt")

# # 2. 모델 추론
# print(model.names)
# model(
#     "city.mp4",
#     save=True,
#     # classes=[0,2],
#     # iou=0.7,
# )


import cv2
from ultralytics import YOLO

# 1. cctv 스트림 주소
# 바로 앞
stream_url = "https://stream6.bcits.go.kr/bucheon/TM061TC08P.stream/playlist.m3u8"

# 사거리
# stream_url = "https://stream6.bcits.go.kr/bucheon/TM138TC10P.stream/chunklist_w685567983.m3u8"

# stream_url = ""https://stream6.bcits.go.kr/bucheon/TM138TC10P.stream/chunklist_w685567983.m3u8""
cap = cv2.VideoCapture(stream_url)


# 2.실시간 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("CCTV URL 확인해주세요.")
        break
    
    cv2.imshow("CCTV", frame)
    # 2-1. 'q'키를 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q 키를 눌러서 종료")
        break
# 3. 자원 해제
cap.release()
cv2.destroyAllWindows()