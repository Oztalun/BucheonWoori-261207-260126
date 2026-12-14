import numpy as np
import cv2 as cv
import os
from datetime import datetime

cap = cv.VideoCapture(0)

save_dir = "04_python/record_videos"
os.makedirs(save_dir, exist_ok=True)  # 폴더가 없으면 자동으로 만들어요

# Define the codec and create VideoWriter object
fourcc = cv.VideoWriter_fourcc(*'XVID')
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # 예: 20260510_143022

out = cv.VideoWriter(f'./04_python/record_videos/output_{timestamp}.avi', fourcc, 20.0, (640,  480))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
    # frame = cv.flip(frame, 1)

    # write the flipped frame
    out.write(frame)

    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break

# Release everything if job is finished
cap.release()
out.release()
cv.destroyAllWindows()