import cv2
from ultralytics import solutions



# 1. 비디오 경로 설정
cap = cv2.VideoCapture(0)
# cap = cv2.VideoCapture("people_blur.mp4")


# 2. 모델 로드
blurer = solutions.ObjectBlurrer(
    model = "yolo11n.pt",
    # model = "yolov11n-face.pt",
    blur_ratio=0.8,             #블러 강도
    classes = [0],
)


# 3. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패 . . .")
        break
    
    # 3-1. 모델 추론
    results = blurer(frame)
    
    # 3-2. 윈도우 창 생성
    cv2.imshow("BLUR", results.plot_im)
    
    if cv2.waitKey(1) & 0xFF == ord('8'):
        blurer.blur_ratio+=1
        print("blur down")
        # print(f"{blurer.blur_ratio}, {type(blurer.blur_ratio)}")
    elif cv2.waitKey(1) & 0xFF == ord('2'):
        blurer.blur_ratio-=1
        print("blur down")
        # print(f"{blurer.blur_ratio}, {type(blurer.blur_ratio)}")
    
    #  3-3. ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break
    

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()
