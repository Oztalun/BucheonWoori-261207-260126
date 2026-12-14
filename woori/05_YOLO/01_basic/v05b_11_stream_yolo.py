import cv2
from ultralytics import YOLO

model = YOLO("yolo11x.pt")
# n -> s -> m -> l -> x

# 1. cctv 스트림 주소
# 바로 앞
stream_url = "https://stream6.bcits.go.kr/bucheon/TM061TC08P.stream/playlist.m3u8"

# 사거리
# stream_url = "https://stream6.bcits.go.kr/bucheon/TM138TC10P.stream/chunklist_w685567983.m3u8"

# stream_url = "https://cctvsec.ktict.co.kr:8082/mgmt004/mgmtcctv00003851D/playlist.m3u8?wmsAuthSign=c2VydmVyX3RpbWU9MTIvMTQvMjAyNiAyOjEwOjA1IEFNJmhhc2hfdmFsdWU9VzRQN2tkUGZXcExib2VuWlFFZSsyZz09JnZhbGlkbWludXRlcz0xMjAmaWQ9NGU3YjFhOGVmZGNhNDZlMmEwYTJhZTY2NWRlMzE3MjMtMTc5NzIxNzgwNTI4OS0yMTM2"
cap = cv2.VideoCapture(stream_url)


# 2.실시간 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("CCTV URL 확인해주세요.")
        break
    results = model(frame, conf=0.2, verbose=False,)
    
    annotated_frame = results[0].plot()
    
    cv2.imshow("CCTV TOLO", annotated_frame)
    # 2-1. 'q'키를 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q 키를 눌러서 종료")
        break
# 3. 자원 해제
cap.release()
cv2.destroyAllWindows()