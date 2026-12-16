from ultralytics import solutions
import cv2
import os
from dotenv import load_dotenv

# .env 의 이메일 정보를 환경변수로 불러옴
load_dotenv()

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("https://strm4.spatic.go.kr/live/461.stream/chunklist_w981663114.m3u8")

# 2. 이메일 정보 설정
from_email = os.getenv("ALARM_FROM_EMAIL")
password = os.getenv("ALARM_APP_PASSWORD")
to_email = os.getenv("ALARM_TO_EMAIL")


# 3. 모델 로드
google_alarm = solutions.SecurityAlarm(
    model = "yolo11n.pt",
    classes = [2],
    records = 5,
)

# 4. smtp 서버 인증
google_alarm.authenticate(from_email, password, to_email)

# 5. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패 . . .")
        break
    
    # 성공했을 때
    # if google_alarm.records<len(google_alarm.clss):
    #     google_alarm.send_email()
    results = google_alarm(frame)
    
    # 윈도우 창 생성
    cv2.imshow("ALARM", results.plot_im)
    
    # ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break

# 6. 자원 해제
cap.release()
cv2.destroyAllWindows()

