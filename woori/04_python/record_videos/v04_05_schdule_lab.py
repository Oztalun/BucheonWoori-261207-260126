# 상황 : 고객사마다 다른 데이터 수집 일정에 맞추어 스케쥴링 해보세요.
import cv2
import os
from datetime import datetime
import schedule
import time



def capture_images(name:str = None):
    # [1단계] 사진을 저장할 폴더 준비
    save_dir = "04_python/captured_images"
    os.makedirs(save_dir, exist_ok=True)  # 폴더가 없으면 자동으로 만들어요

    # [2단계] 카메라를 켭니다 (0 = 내 컴퓨터의 첫 번째 카메라)
    cap = cv2.VideoCapture(0)

    # [3단계] 사진 한 장을 찍습니다
    success, frame = cap.read()  # success=True면 성공, frame=찍힌 이미지
    if success:
        # 사진 파일명: 찍은 시간을 쓰면 여러 장을 찍어도 이름이 겹치지 않아요
        if name == None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # 예: 20260510_143022
            file_path = os.path.join(save_dir, f"result_{timestamp}.jpg")
        else :
            file_path = os.path.join(save_dir, f"{name}.jpg")
            

        # 파일로 저장
        cv2.imwrite(file_path, frame)
        print(f"사진이 저장됐습니다: {file_path}")
    else:
        print("카메라를 찾을 수 없어요")

    # [4단계] 카메라를 끕니다 (사용 후 반드시 해제)
    cap.release()

# 반복 여부(매 초/분/시 마다=False, 지정된 시간마다=True/ every=반복되는 시간 hour, min, sec)
def repeat_at(repeat:bool, every:str, hour:int = None , min:int = None, sec:int = None):
    
    # 스케쥴러 설정
    if repeat == True:
        # if every == "hour":
        #     raise Exception("몇분에 실행할지 입력해주세요")
        #     schedule.every().day.do(capture_images)
        #     print(f"{interval_time}시 마다 데이터를 수집합니다.")
        if every == "min":
            if min == None:
                raise Exception("몇분에 실행할지 입력해주세요")
            elif sec == None:
                schedule.every().hour.at(str(min)+":00").do(capture_images)
            else :
                schedule.every().hour.at(str(min)+":"+str(sec)).do(capture_images)
            print(f"{min}분이 될 때 마다 데이터를 수집합니다.")
        elif every == "sec":
            schedule.every().minute.at(str(sec)).do(capture_images)
            print(f"{sec}초가 될 때 마다 데이터를 수집합니다.")
    else :
        if every == "hour":
            schedule.every(hour).hour.do(capture_images)
            print(f"{hour}시간 간격으로 데이터를 수집합니다.")
        elif every == "min":
            schedule.every(min).minute.do(capture_images)
            print(f"{min}분 간격으로 데이터를 수집합니다.")
        elif every == "sec":
            schedule.every(sec).seconds.do(capture_images)
            print(f"{sec}초 간격으로 데이터를 수집합니다.")


# 사진 캡쳐 간격 설정
interval_time = 5

repeat_at(False, "sec", sec=10)

# 스케쥴러 실행
while True:
    schedule.run_pending()      # 설정된 작업을 실행
    time.sleep(1)