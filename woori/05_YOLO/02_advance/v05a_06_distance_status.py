import cv2
from ultralytics import solutions

# 거리기반 상태 분류
    # 입력 영상은 자유롭게
    # 픽셀 거리는 자유롭게 설정
    # 기본 상태는 Danger, Warning, Safe + @
    # 영상이 아닌 터미널에 출력이 되도록 해주세요.
cap = cv2.VideoCapture("distance_status.mp4")

distance = solutions.DistanceCalculation(
    model = "yolo11n.pt",
    classes = [0, 2]
)

cv2.namedWindow("DISTANCE_STATUS", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("DISTANCE_STATUS", distance. mouse_event_for_distance)
    
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("읽어오기 실패...")
        break
    
    results = distance.process(frame)
    cv2.imshow("DISTANCE_STATUS", results.plot_im)
    if results.pixels_distance:
        people_distance = results.pixels_distance/250
        # print(f"{people_distance:.2f}M 떨어져있습니다.")
    
        if people_distance <0.5:
            print(f"{people_distance:.2f}M 떨어져있습니다.\tdanger")
            
        elif people_distance < 1.5:
            print(f"{people_distance:.2f}M 떨어져있습니다.\twarning")
        else :
            print(f"{people_distance:.2f}M 떨어져있습니다.\tsafe")
        
        
    
    # 3-3. ;눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord(';'):
        print(";키를 눌러서 종료")
        break
    

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()