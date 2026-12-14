# Data 학습 페이지 README

> **페이지:** [Data --- 학습
> 허브](https://261207-260126-bucheon.vercel.app/data.html)\
> **주제:** AI 학습을 위한 데이터 수집 · 로컬 촬영 · 자동 수집 · 데이터
> 증강 · 데이터 라벨링\
> **문서 기준:** 웹페이지에서 확인되는 콘텐츠와 예제 코드를 정리한 문서

------------------------------------------------------------------------

## 목차

-   [1. 페이지 개요](#1-페이지-개요)
-   [2. 전체 학습 로드맵](#2-전체-학습-로드맵)
-   [3. 01 데이터 수집](#3-01-데이터-수집)
-   [4. 02 데이터 수집 탐구](#4-02-데이터-수집-탐구)
-   [5. 03 로컬 데이터 수집](#5-03-로컬-데이터-수집)
-   [6. 04 함수로 만들기](#6-04-함수로-만들기)
-   [7. 05 스케줄 자동 수집](#7-05-스케줄-자동-수집)
-   [8. 06 데이터 증강](#8-06-데이터-증강)
-   [9. 07 데이터 라벨링](#9-07-데이터-라벨링)
-   [10. 데이터셋 구성과 YOLO 형식](#10-데이터셋-구성과-yolo-형식)
-   [11. 설치 라이브러리 모음](#11-설치-라이브러리-모음)
-   [12. 학습 진행 순서](#12-학습-진행-순서)
-   [13. 주의사항 및 보완 사항](#13-주의사항-및-보완-사항)
-   [14. 참고 링크](#14-참고-링크)

------------------------------------------------------------------------

## 1. 페이지 개요

이 페이지는 AI 모델을 학습시키기 위한 데이터 준비 과정을 단계별로
안내한다.

AI 모델은 학습에 사용할 사진·영상 등의 예시 데이터가 필요하다. 데이터
준비 과정은 크게 다음과 같다.

1.  공개 데이터셋이나 외부 데이터 소스에서 데이터를 확보한다.
2.  만들 서비스에 필요한 데이터가 무엇인지 탐구한다.
3.  웹캠 등 로컬 장치로 직접 데이터를 촬영한다.
4.  촬영 코드를 함수로 구성해 재사용한다.
5.  스케줄러를 이용해 일정 간격으로 자동 수집한다.
6.  회전·밝기·반전 등 이미지 변환으로 데이터 양과 다양성을 늘린다.
7.  이미지 속 객체의 위치와 종류를 라벨링해 AI 학습 형식으로 저장한다.

### 페이지 구성 요소

-   상단의 Data 제목과 학습 주제 소개
-   메인 페이지로 이동하는 링크 및 뒤로가기 버튼
-   `Data 로드맵`
-   01\~07 단계별 학습 콘텐츠
-   단계별 설명, 코드 예제, 설치 명령어, 코드 설명, FAQ, 용어 설명
-   공개 데이터 및 라벨링 도구로 이동하는 외부 링크
-   단계별 입력 영역 및 학습 진행 표시 요소

페이지의 로드맵은 데이터 수집부터 라벨링까지 이어지는 학습 흐름을
보여준다.

------------------------------------------------------------------------

## 2. 전체 학습 로드맵

  --------------------------------------------------------------------------
  단계              주제              핵심 내용         결과물
  ----------------- ----------------- ----------------- --------------------
  01                데이터 수집       공개 데이터셋     원본 데이터
                                      탐색 및 다운로드  

  02                데이터 수집 탐구  만들 서비스와     데이터 수집 계획
                                      필요한 데이터     
                                      정의              

  03                로컬 데이터 수집  웹캠으로 사진     이미지 파일
                                      촬영 및 저장      

  04                함수로 만들기     촬영 코드를       `capture_images()`
                                      함수로 재사용     
                                      가능하게 구성     

  05                스케줄 자동 수집  일정 간격으로     자동 수집 이미지
                                      촬영 함수 실행    

  06                데이터 증강       이미지            증강 이미지
                                      회전·밝기·반전 등 
                                      변환              

  07                데이터 라벨링     객체 위치와       YOLO 라벨 파일
                                      클래스 기록       
  --------------------------------------------------------------------------

**전체 흐름**

`공개 데이터 탐색 → 수집 대상 결정 → 직접 촬영 → 함수화 → 자동 수집 → 데이터 증강 → 라벨링 → 모델 학습`

------------------------------------------------------------------------

## 3. 01 데이터 수집

### 목적

AI 학습에는 많은 예시 사진과 영상이 필요하다. 직접 모든 데이터를
촬영하는 방법 외에도 공개 데이터 제공 사이트에서 기존 데이터셋을
내려받아 사용할 수 있다.

### 주요 공개 데이터 소스 5가지

  ----------------------------------------------------------------------------
  서비스                  주소                         설명
  ----------------------- ---------------------------- -----------------------
  AI Hub                  https://www.aihub.or.kr      한국 정부가 제공하는 AI
                                                       데이터 플랫폼. 한국어
                                                       음성, 이미지, 영상 등
                                                       다양한 데이터셋을
                                                       제공한다.

  CrowdHuman              https://www.crowdhuman.org   사람 탐지(Object
                                                       Detection) 학습에
                                                       활용할 수 있는 이미지
                                                       데이터셋. 사람 위치
                                                       정보가 라벨링되어 있다.

  서울 열린데이터광장     https://data.seoul.go.kr     서울시의 공공 데이터
                                                       제공 서비스. CCTV,
                                                       교통, 인구 등 다양한
                                                       데이터를 제공한다.

  Pexels                  https://www.pexels.com       사진과 영상 자료를
                                                       제공하는 플랫폼.
                                                       페이지에서는 상업적
                                                       이용도 가능한 자료
                                                       소스로 소개한다. 실제
                                                       사용 전 개별 라이선스를
                                                       확인한다.

  EarthCam                https://www.earthcam.com     전 세계의 실시간 카메라
                                                       영상 제공 서비스. 야외
                                                       환경 데이터 수집에
                                                       참고할 수 있다.
  ----------------------------------------------------------------------------

### 추가 데이터 링크 모음

  ----------------------------------------------------------------------------------------------------------
  서비스                  주소                                                       설명
  ----------------------- ---------------------------------------------------------- -----------------------
  공공데이터포털          https://www.data.go.kr                                     대한민국 정부 부처의
                                                                                     공공 데이터 통합 포털

  Kaggle Datasets         https://www.kaggle.com/datasets                            다양한 공개 데이터셋과
                                                                                     머신러닝 커뮤니티,
                                                                                     경진대회 및 노트북 환경
                                                                                     제공

  Hugging Face Datasets   https://huggingface.co/datasets                            자연어 처리(NLP),
                                                                                     컴퓨터 비전 등 AI
                                                                                     학습용 데이터셋 허브

  UCI ML Repository       https://archive.ics.uci.edu                                분류·회귀 등 머신러닝
                                                                                     연구에 사용되는
                                                                                     전통적인 데이터셋
                                                                                     저장소

  Google Dataset Search   https://datasetsearch.research.google.com                  웹에 공개된 데이터셋을
                                                                                     검색하는 메타 검색
                                                                                     서비스

  Roboflow Universe       https://universe.roboflow.com                              컴퓨터 비전 데이터셋
                                                                                     공유 플랫폼

  Open Images Dataset     https://storage.googleapis.com/openimages/web/index.html   Google의 대규모 이미지
                                                                                     데이터셋. 객체 라벨과
                                                                                     바운딩 박스 정보 포함

  COCO Dataset            https://cocodataset.org                                    객체 탐지, 이미지 분할,
                                                                                     이미지 캡셔닝 등에
                                                                                     활용되는 데이터셋

  ImageNet                https://www.image-net.org                                  대규모 시각 객체 인식
                                                                                     데이터베이스
  ----------------------------------------------------------------------------------------------------------

### 데이터 수집 시 확인할 사항

-   만들려는 AI 서비스의 목적과 데이터 종류가 일치하는가?
-   이미지·영상의 해상도와 품질이 충분한가?
-   라벨이 이미 포함되어 있는가?
-   상업적 이용 및 재배포가 허용되는가?
-   개인정보, 초상권, 저작권 문제가 없는가?
-   학습·검증·테스트 데이터로 나눌 수 있는가?

> 데이터가 무료로 다운로드된다는 사실만으로 상업적 이용이나 재배포가
> 자동으로 허용되는 것은 아니다. 각 데이터셋의 라이선스와 이용 조건을
> 확인해야 한다.

------------------------------------------------------------------------

## 4. 02 데이터 수집 탐구

### 목적

만들고 싶은 서비스를 먼저 정하고, 해당 서비스를 구현하기 위해 어떤
데이터가 필요한지 탐구하는 단계다.

페이지의 핵심 안내는 다음과 같다.

> 만들고 싶은 서비스를 정하고 필요한 데이터를 탐구한다.

### 탐구 질문

페이지에는 `탐구 질문` 입력 영역이 마련되어 있다. 입력 영역에 작성할 수
있는 탐구 항목은 다음과 같이 구성할 수 있다.

1.  어떤 AI 서비스를 만들 것인가?
2.  AI가 인식하거나 예측해야 하는 대상은 무엇인가?
3.  학습에 필요한 데이터는 이미지, 영상, 음성, 텍스트 중 무엇인가?
4.  데이터는 어디에서 확보할 것인가?
5.  데이터가 얼마나 필요한가?
6.  데이터에 라벨링이 필요한가?
7.  데이터 수집 과정에서 지켜야 할 라이선스와 개인정보 조건은 무엇인가?

### 작성 예시

  항목               예시
  ------------------ ------------------------------
  제작 서비스        사람을 감지하는 CCTV 분석 AI
  인식 대상          사람
  데이터 종류        사람 이미지 및 영상
  데이터 확보 방법   공개 데이터셋 + 직접 촬영
  라벨링             사람 영역 바운딩 박스
  학습 결과          사람 객체 탐지 모델

※ 위 표는 탐구 영역을 활용하기 위한 작성 예시다. 페이지에 고정된
정답이나 특정 서비스가 지정되어 있는 것은 아니다.

------------------------------------------------------------------------

## 5. 03 로컬 데이터 수집

### 목적

웹캠을 이용해 직접 사진을 촬영하고, 촬영한 이미지를 컴퓨터의 폴더에
저장한다.

### 동작 순서

1.  이미지를 저장할 폴더를 준비한다.
2.  컴퓨터의 카메라를 연결한다.
3.  카메라에서 프레임 한 장을 읽는다.
4.  현재 시간을 파일명에 포함해 이미지를 저장한다.
5.  카메라 자원을 해제한다.

### 필요한 라이브러리

``` bash
pip install opencv-python
```

### 라이브러리 설명

  라이브러리   역할
  ------------ -----------------------------------------
  `cv2`        OpenCV. 카메라 영상 획득 및 이미지 처리
  `os`         폴더 생성 및 파일 경로 처리
  `datetime`   현재 날짜와 시간을 이용한 파일명 생성

### 전체 코드: 카메라 촬영 후 파일 저장

``` python
import cv2
import os
from datetime import datetime

# [1단계] 사진을 저장할 폴더 준비
save_dir = "./captured_images"
os.makedirs(save_dir, exist_ok=True)

# [2단계] 카메라 연결 (0 = 첫 번째 카메라)
cap = cv2.VideoCapture(0)

# [3단계] 사진 한 장 촬영
success, frame = cap.read()

if success:
    # 촬영 시간으로 파일명 생성
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    file_path = os.path.join(
        save_dir,
        f"result_{timestamp}.jpg"
    )

    # 이미지 파일 저장
    cv2.imwrite(file_path, frame)
    print(f"사진이 저장됐습니다: {file_path}")
else:
    print("카메라를 찾을 수 없어요")

# [4단계] 카메라 자원 해제
cap.release()
```

### 코드 설명

  코드                    역할
  ----------------------- ------------------------------
  `cv2.VideoCapture(0)`   첫 번째 카메라 연결
  `cap.read()`            카메라에서 프레임 한 장 읽기
  `cv2.imwrite()`         이미지를 파일로 저장
  `os.makedirs()`         저장 폴더가 없으면 생성
  `datetime.now()`        현재 날짜와 시간 가져오기
  `cap.release()`         카메라 자원 해제

### 저장 위치

프로그램을 실행한 작업 디렉터리에 다음 폴더가 생성된다.

``` text
프로젝트/
└── captured_images/
    └── result_20261209_143022.jpg
```

파일명은 다음 형식을 사용한다.

``` text
result_년월일_시분초.jpg
```

### 자주 묻는 질문

**Q. cv2는 어떻게 설치하나요?**

``` bash
pip install opencv-python
```

**Q. 사진은 어디에 저장되나요?**

프로그램을 실행한 폴더 안의 `captured_images` 폴더다. 폴더가 없으면
코드가 자동으로 생성한다.

**Q. 카메라가 두 대라면 어떤 번호를 사용하나요?**

-   `cv2.VideoCapture(0)`: 첫 번째 카메라
-   `cv2.VideoCapture(1)`: 두 번째 카메라

카메라 번호를 바꾸어 테스트한다.

**Q. 사진 여러 장을 한 번에 찍으려면?**

`cap.read()`를 `for` 또는 `while` 반복문 안에 넣어 여러 번 실행한다.

**Q. `cap.release()`를 빠뜨리면 어떻게 되나요?**

카메라 자원이 해제되지 않아 다른 프로그램에서 카메라를 사용하지 못할 수
있다. 촬영이 끝나면 반드시 자원을 해제한다.

### 용어

-   **웹캠(Webcam):** 컴퓨터에 연결된 카메라
-   **타임스탬프(Timestamp):** 특정 시점의 날짜와 시간. 파일명에
    사용하면 촬영한 이미지의 이름이 겹치는 것을 줄일 수 있다.

참고: [OpenCV 공식 문서 - 카메라 영상 다루기](https://docs.opencv.org/)

------------------------------------------------------------------------

## 6. 04 함수로 만들기

### 목적

03번에서 작성한 촬영 과정을 함수 하나로 묶는다. 함수로 만들면 촬영
코드를 반복해서 작성하지 않고 함수 이름만 호출하면 된다.

### 핵심 개념

-   **함수 정의:** `def 함수이름():` 형태로 실행할 코드를 묶어 이름을
    붙이는 것
-   **함수 호출:** `함수이름()` 형태로 정의한 코드를 실행하는 것

### 03번 코드와 04번 코드 비교

  -----------------------------------------------------------------------
  구분                    03번: 코드 그대로       04번: 함수 사용
  ----------------------- ----------------------- -----------------------
  실행                    위에서 아래로 실행      함수 이름을 호출할 때
                                                  실행

  여러 장 촬영            코드를 반복 작성하거나  `capture_images()`를
                          반복문 사용             다시 호출

  재사용                  상대적으로 불편         함수 호출로 재사용 가능

  다음 단계               직접 실행               05번 스케줄러에 함수
                                                  전달
  -----------------------------------------------------------------------

### 전체 코드: 함수로 만든 촬영 코드

``` python
import cv2
import os
from datetime import datetime

def capture_images():
    # 1. 저장 디렉터리 설정
    save_dir = "./captured_images"
    os.makedirs(save_dir, exist_ok=True)

    # 2. 카메라 연결
    cap = cv2.VideoCapture(0)

    # 3. 프레임 읽기
    success, frame = cap.read()

    if success:
        print("프레임 읽기 성공")

        # 현재 시간 기반 파일명 생성
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(
            save_dir,
            f"result_{timestamp}.jpg"
        )

        # 이미지 파일 저장
        cv2.imwrite(file_path, frame)
        print(f"사진이 저장됐습니다. {file_path}")
    else:
        print("프레임 읽기 실패")

    # 4. 자원 해제
    cap.release()
    cv2.destroyAllWindows()


# 함수 호출
capture_images()
```

### 코드 설명

  코드                        역할
  --------------------------- -------------------------
  `def capture_images():`     촬영 기능을 함수로 정의
  `capture_images()`          촬영 함수 실행
  `os.makedirs()`             저장 폴더 생성
  `cap.read()`                카메라 프레임 읽기
  `cv2.imwrite()`             이미지 저장
  `cap.release()`             카메라 연결 해제
  `cv2.destroyAllWindows()`   OpenCV가 생성한 창 닫기

### 용어

-   **함수 정의(Function Definition):** 실행할 코드를 묶어 함수로 만드는
    것
-   **함수 호출(Function Call):** 함수 이름을 사용해 실행하는 것
-   **`destroyAllWindows()`:** OpenCV가 열어 둔 창을 모두 닫는 기능

참고: [Python 공식 튜토리얼 - 함수
정의하기](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

------------------------------------------------------------------------

## 7. 05 스케줄 자동 수집

### 목적

04번에서 만든 `capture_images()` 함수를 일정한 간격으로 자동 실행한다.

스케줄러를 사용하면 사용자가 매번 촬영 버튼을 누르지 않아도 정해진
간격으로 데이터가 수집된다.

### 필요한 라이브러리

``` bash
pip install schedule
```

### 주요 라이브러리

  라이브러리   역할
  ------------ ------------------------------
  `cv2`        카메라 연결 및 이미지 촬영
  `os`         저장 폴더 및 파일 경로 관리
  `datetime`   촬영 시간 기반 파일명 생성
  `schedule`   일정 간격으로 함수 실행 예약
  `time`       반복 실행 사이에 대기

### 전체 코드: 5초 간격 자동 촬영

``` python
import cv2
import os
from datetime import datetime
import schedule
import time

# 사진 캡처 간격 설정
interval_time = 5


def capture_images():
    # 1. 저장 디렉터리 설정
    save_dir = "./captured_images"
    os.makedirs(save_dir, exist_ok=True)

    # 2. 카메라 연결
    cap = cv2.VideoCapture(0)

    # 3. 프레임 읽기
    success, frame = cap.read()

    if success:
        print("프레임 읽기 성공")

        # 현재 시간 기반 파일명 생성
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(
            save_dir,
            f"result_{timestamp}.jpg"
        )

        # 이미지 파일 저장
        cv2.imwrite(file_path, frame)
        print(f"사진이 저장됐습니다. {file_path}")
    else:
        print("프레임 읽기 실패")

    # 4. 자원 해제
    cap.release()
    cv2.destroyAllWindows()


# 스케줄러 설정
schedule.every(interval_time).seconds.do(capture_images)

print(f"{interval_time}초 간격으로 데이터를 수집합니다.")

# 스케줄러 실행
while True:
    schedule.run_pending()
    time.sleep(1)
```

### 코드 설명

  ------------------------------------------------------------------------------------------------
  코드                                                         역할
  ------------------------------------------------------------ -----------------------------------
  `interval_time = 5`                                          촬영 간격을 5초로 설정

  `schedule.every(interval_time).seconds.do(capture_images)`   5초마다 실행할 함수를 예약

  `schedule.run_pending()`                                     실행 시간이 된 예약 작업 실행

  `time.sleep(1)`                                              1초 대기 후 예약 작업 확인

  `while True`                                                 스케줄러를 계속 실행
  ------------------------------------------------------------------------------------------------

### 촬영 간격 변경하기

``` python
interval_time = 5
```

숫자를 변경하면 촬영 간격을 조절할 수 있다.

예를 들어 다음과 같다.

    설정값 촬영 간격
  -------- -----------
       `1` 1초
       `5` 5초
      `10` 10초
      `60` 60초(1분)

### 프로그램 종료

`while True`는 무한 반복문이므로 프로그램이 자동으로 종료되지 않는다.

터미널에서 다음 단축키를 누르면 종료할 수 있다.

``` text
Ctrl + C
```

### 용어

-   **스케줄러(Scheduler):** 정해 둔 시간이나 간격에 따라 작업을 자동
    실행하는 도구
-   **`.do(함수)`:** 실행할 함수 자체를 스케줄러에 전달한다. 이때
    `capture_images()`가 아니라 `capture_images`처럼 괄호 없이 함수
    이름을 전달한다.

참고: [schedule 공식 문서](https://schedule.readthedocs.io/)

------------------------------------------------------------------------

## 8. 06 데이터 증강

### 목적

원본 이미지 한 장을 회전, 밝기 조절, 반전 등의 방식으로 변형해 학습
데이터를 늘리는 기법이다.

데이터가 적으면 AI 모델이 특정 각도나 밝기 등 제한된 환경에만 익숙해질
수 있다. 다양한 형태로 변형한 이미지를 추가하면 모델이 여러 조건에
대응하는 데 도움이 된다.

### 페이지에 소개된 증강 예시

페이지에는 앵무새 이미지 한 장에 여러 변환을 적용한 비교 이미지가
소개되어 있다.

-   Original
-   RGBShift
-   HueSaturationValue
-   ChannelShuffle
-   CLAHE
-   RandomContrast
-   RandomGamma
-   RandomBrightness
-   Blur
-   MedianBlur
-   ToGray
-   JpegCompression

### 기본 실습에서 사용하는 변환

1.  원본 이미지 불러오기
2.  90도 회전
3.  밝기를 원본의 50%로 조절
4.  좌우 반전
5.  원본과 변환 결과 시각화
6.  변환 이미지 저장

### 필요한 라이브러리 설치

``` bash
pip install pillow matplotlib
```

### 라이브러리 설명

  라이브러리     역할
  -------------- -------------------------
  `Pillow`       이미지 열기, 변환, 저장
  `matplotlib`   이미지 및 그래프 시각화

### 필요한 라이브러리 불러오기

``` python
from PIL import Image, ImageEnhance, ImageOps
import matplotlib.pyplot as plt
```

### 전체 코드: 3가지 이미지 변환

``` python
from PIL import Image, ImageEnhance, ImageOps
import matplotlib.pyplot as plt

# [1단계] 이미지 불러오기
# 이미지 파일 경로를 입력한다.
img = Image.open("이미지_파일_경로.jpg")
img = img.convert("RGB")

# [2단계] 회전 - 90도 반시계 방향
img_rotated = img.rotate(90)

# [3단계] 밝기 조절 - 원본의 50%
enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5)

# [4단계] 좌우 반전
img_flip = ImageOps.mirror(img)

# [5단계] 원본과 변환 결과 시각화
fig, ax = plt.subplots(2, 3, figsize=(20, 10))

# 원본
ax[0, 0].imshow(img)
ax[0, 0].axis("off")
ax[0, 0].set_title("Original")

# 회전
ax[0, 1].imshow(img_rotated)
ax[0, 1].axis("off")
ax[0, 1].set_title("Rotated 90")

# 밝기
ax[0, 2].imshow(img_brightness)
ax[0, 2].axis("off")
ax[0, 2].set_title("Brightness")

# 좌우 반전
ax[1, 0].imshow(img_flip)
ax[1, 0].axis("off")
ax[1, 0].set_title("Flip")

plt.show()

# [6단계] 변환 이미지 저장
img_rotated.save("./img_rotated.jpg")
img_brightness.save("./img_brightness.jpg")
img_flip.save("./img_flip.jpg")

print("이미지 저장이 잘 됐습니다.")
```

### 코드 설명

  ---------------------------------------------------------------------------------
  코드                                          결과
  --------------------------------------------- -----------------------------------
  `img.rotate(90)`                              이미지를 90도 회전

  `ImageEnhance.Brightness(img).enhance(0.5)`   밝기를 원본의 50%로 조절

  `ImageOps.mirror(img)`                        이미지를 좌우 반전

  `Image.open()`                                이미지 파일 열기

  `img.convert("RGB")`                          RGB 색상 모드로 변환

  `plt.show()`                                  변환 결과를 화면에 표시

  `img.save()`                                  변환된 이미지 저장
  ---------------------------------------------------------------------------------

### 저장되는 파일

``` text
프로젝트/
├── 이미지_파일_경로.jpg
├── img_rotated.jpg
├── img_brightness.jpg
└── img_flip.jpg
```

### 자주 묻는 질문

**Q. 데이터 증강은 왜 필요한가요?**

학습 이미지가 적으면 모델이 특정 각도나 밝기에서만 잘 작동할 수 있다.
이미지 변형을 통해 데이터의 다양성을 늘릴 수 있다.

**Q. 회전·밝기·반전 외에 다른 변환도 있나요?**

있다. 예를 들어 다음과 같은 변환을 사용할 수 있다.

-   `ImageFilter.BLUR`: 이미지 흐리게 만들기
-   `ImageOps.grayscale`: 흑백 이미지로 변환
-   `ImageEnhance.Contrast`: 대비 조절

Pillow만으로도 다양한 이미지 변환을 수행할 수 있다.

**Q. PIL과 OpenCV 중 어떤 것을 사용해야 하나요?**

  목적                       권장 도구
  -------------------------- -------------
  이미지 파일 변환 및 저장   PIL(Pillow)
  실시간 이미지 처리         OpenCV
  카메라 연동                OpenCV

**Q. PNG가 아닌 이미지도 사용할 수 있나요?**

`Image.open()`은 JPG, BMP, TIFF 등 다양한 이미지 형식을 지원한다.

`convert("RGB")`는 PNG의 투명 채널(RGBA)을 제거하고 RGB로 변환할 때
유용하다. JPG는 이미 RGB인 경우 생략할 수 있다.

**Q. YOLO 학습에는 증강 이미지를 어떻게 사용하나요?**

이미지는 `images/train`, 같은 이름의 라벨 `.txt` 파일은 `labels/train`에
저장한다. 이미지와 라벨 파일의 기본 파일명은 서로 일치해야 한다.

### 용어

-   **데이터 증강(Data Augmentation):** 원본 데이터를 변형해 학습
    데이터의 양과 다양성을 늘리는 작업
-   **Pillow(PIL):** Python에서 이미지 파일을 열고 변환하고 저장하는
    라이브러리

참고: [Pillow 공식 문서](https://pillow.readthedocs.io/)

------------------------------------------------------------------------

## 9. 07 데이터 라벨링

### 목적

AI가 이미지 속 객체를 학습할 수 있도록 객체의 종류와 위치를 표시하는
작업이다.

예를 들어 이미지 안에 사람이 있다면 사람을 둘러싸는 사각형을 그리고,
해당 객체가 `person`이라는 클래스임을 기록한다.

페이지에서는 라벨링 결과를 CSV·JSON 등으로 내보낼 수 있다고 소개하며,
YOLO 학습을 위한 `.txt` 좌표 형식도 설명한다.

### 라벨링 도구

  -----------------------------------------------------------------------
  도구                    방식                    설명
  ----------------------- ----------------------- -----------------------
  LabelImg                로컬 설치형             PC에서 사용하는 무료
                                                  오픈소스 라벨링 도구.
                                                  페이지에서는 2024년
                                                  보관 상태 및 Label
                                                  Studio로의 이전을
                                                  안내한다.

  Roboflow                웹 기반                 브라우저에서 라벨링, 팀
                                                  협업, 자동 데이터 증강
                                                  등을 지원

  Label Studio            로컬·웹 겸용            무료 오픈소스 라벨링
                                                  도구. 박스·폴리곤 등
                                                  다양한 라벨링과 YOLO
                                                  형식 내보내기를 지원
  -----------------------------------------------------------------------

### 도구 링크

-   LabelImg: https://github.com/HumanSignal/labelImg
-   Roboflow: https://roboflow.com
-   Label Studio: https://labelstud.io

### Label Studio 설치 및 실행

``` bash
pip install label-studio
```

설치가 끝나면 다음 명령어로 실행한다.

``` bash
label-studio start
```

브라우저에서 다음 주소로 접속한다.

``` text
http://localhost:8080
```

#### 오류 해결

다음과 같은 오류가 발생하는 경우:

``` text
TypeError: Unknown option 'send_default_pii'
```

페이지에서 안내하는 해결 명령은 다음과 같다.

``` bash
pip install "sentry-sdk<3"
```

설치 후 다시 실행한다.

``` bash
label-studio start
```

### AI 초안 라벨링: YOLO-World

사람이 모든 객체를 직접 표시하는 대신 AI 모델이 먼저 객체를 탐지하고
라벨 초안을 만들도록 할 수 있다.

페이지에서는 Ultralytics의 YOLO-World 모델을 사용한다.

#### 설치

``` bash
pip install ultralytics
```

#### 전체 코드: 자동 라벨링

``` python
from ultralytics import YOLOWorld

# 글자로 클래스를 지정할 수 있는 탐지 모델
model = YOLOWorld("yolov8s-worldv2.pt")

# 이미지 탐지 및 YOLO txt 라벨 저장
model.predict(
    "라벨링할_이미지_경로.jpg",
    save_txt=True
)
```

#### 코드 설명

  -----------------------------------------------------------------------
  코드                                역할
  ----------------------------------- -----------------------------------
  `YOLOWorld("yolov8s-worldv2.pt")`   YOLO-World 모델 불러오기

  `model.predict()`                   이미지에서 객체 탐지

  `save_txt=True`                     탐지 결과를 YOLO 형식의 TXT 파일로
                                      저장

  `runs/detect/predict/labels/`       예측 라벨 TXT 파일이 생성되는 기본
                                      위치
  -----------------------------------------------------------------------

자동 라벨링 결과는 완벽하지 않을 수 있으므로 사람이 직접 확인하고
수정해야 한다.

------------------------------------------------------------------------

## 10. 데이터셋 구성과 YOLO 형식

### YOLO 라벨 파일 구조

YOLO의 객체 탐지 라벨은 일반적으로 이미지마다 같은 이름의 `.txt` 파일을
사용한다.

한 줄에 객체 하나를 기록하며 다음 5개 값을 사용한다.

``` text
class x_center y_center width height
```

  항목         의미
  ------------ ---------------------------
  `class`      객체 클래스 번호
  `x_center`   바운딩 박스 중심의 X 좌표
  `y_center`   바운딩 박스 중심의 Y 좌표
  `width`      바운딩 박스 너비
  `height`     바운딩 박스 높이

좌표와 크기는 픽셀 단위가 아니라 이미지 크기를 기준으로 정규화한 0\~1
사이의 비율이다.

### 정규화 계산

이미지의 너비를 `image_width`, 높이를 `image_height`라고 할 때:

``` text
x_center = 바운딩 박스 중심 X 픽셀 좌표 / 이미지 너비
y_center = 바운딩 박스 중심 Y 픽셀 좌표 / 이미지 높이
width     = 바운딩 박스 너비 픽셀 / 이미지 너비
height    = 바운딩 박스 높이 픽셀 / 이미지 높이
```

### YOLO 라벨 예시

``` text
# 형식: class x_center y_center width height
0 0.525 0.376 0.284 0.418
```

위 예시는 클래스 번호가 `0`인 객체가 이미지의 중앙 부근에 있으며, 이미지
전체를 기준으로 너비 0.284, 높이 0.418의 바운딩 박스를 가진다는 의미다.

### 클래스 번호와 클래스 이름

YOLO 라벨 TXT에는 클래스 이름이 아니라 번호가 저장된다.

예를 들어:

``` text
0 0.49 0.60 0.23 0.39
```

이 파일만 보면 `0`이 사람인지 자동차인지 알 수 없다.

클래스 번호와 이름을 대응시키는 정보가 필요하다.

### classes.txt 예시

``` text
person
bicycle
car
```

각 줄의 순서가 클래스 번호가 된다.

    번호 클래스 이름
  ------ -------------
       0 person
       1 bicycle
       2 car

### classes.txt 유무에 따른 차이

  구분                    결과
  ----------------------- ----------------------------------------------
  클래스 이름 정보 없음   라벨이 `0`, `2`와 같은 번호로 표시될 수 있음
  클래스 이름 정보 있음   `person`, `car`처럼 객체 이름으로 확인 가능

### YOLO-World 모델에서 classes.txt 생성하기

페이지에서는 `model.names`에 저장된 클래스 번호와 이름을 읽어 파일로
저장하는 방법을 소개한다.

``` python
from ultralytics import YOLOWorld

model = YOLOWorld("yolov8s-worldv2.pt")

# 클래스 번호와 이름이 저장된 딕셔너리
names = model.names

# classes.txt 파일 생성
with open("classes.txt", "w") as f:
    # 클래스 번호 순서대로 이름 기록
    for number in names:
        name = names[number]
        f.write(name + "\n")

print("classes.txt 저장 완료")
```

### 중요한 참고 사항: 학습 시 data.yaml 사용

페이지에서 강조하는 내용은 다음과 같다.

> 학습(`model.train`)에는 classes.txt 대신 `data.yaml`의 `names`를
> 사용한다.

Roboflow에서 YOLO 형식으로 Export하면 `data.yaml`이 자동으로 생성된다.

즉, `classes.txt`는 클래스 이름을 확인하기 위한 보조 파일로 활용할 수
있지만, Ultralytics YOLO 학습 데이터셋에서는 `data.yaml`의 `names`
설정이 중요하다.

### 일반적인 YOLO 데이터셋 폴더 예시

``` text
dataset/
├── data.yaml
├── images/
│   ├── train/
│   │   ├── image1.jpg
│   │   └── image2.jpg
│   ├── val/
│   │   └── image3.jpg
│   └── test/
│       └── image4.jpg
└── labels/
    ├── train/
    │   ├── image1.txt
    │   └── image2.txt
    ├── val/
    │   └── image3.txt
    └── test/
        └── image4.txt
```

### data.yaml 예시

``` yaml
path: ./dataset

train: images/train
val: images/val
test: images/test

names:
  0: person
  1: bicycle
  2: car
```

※ 위 폴더 구조와 YAML은 YOLO 데이터셋을 이해하기 위한 예시다. 실제
프로젝트의 클래스와 파일 경로에 맞게 수정해야 한다.

### 용어

-   **바운딩 박스(Bounding Box):** 이미지 안의 객체를 둘러싸는 사각형
-   **정규화(Normalization):** 픽셀 좌표를 이미지 크기로 나누어 0\~1
    사이의 비율로 변환하는 것
-   **자동 라벨링:** AI가 객체 위치를 먼저 표시하고 사람이 결과를
    검수하는 방식
-   **능동 학습(Active Learning):** 모델이 판단하기 어려워하는 데이터를
    중심으로 사람이 라벨링하는 방식
-   **합성 데이터(Synthetic Data):** 실제 촬영 대신 생성 AI 또는
    시뮬레이션 등으로 만든 학습 데이터

### 관련 링크

-   [Ultralytics - YOLO 데이터셋
    형식](https://docs.ultralytics.com/datasets/detect/)
-   [Label Studio](https://labelstud.io)
-   [Roboflow](https://roboflow.com)

------------------------------------------------------------------------

## 11. 설치 라이브러리 모음

페이지의 예제를 실행하기 위해 필요한 라이브러리를 한 번에 설치하려면
다음 명령을 사용할 수 있다.

``` bash
pip install opencv-python schedule pillow matplotlib ultralytics
```

Label Studio를 사용할 경우 추가로 설치한다.

``` bash
pip install label-studio
```

Label Studio 실행:

``` bash
label-studio start
```

### 라이브러리별 사용 단계

  라이브러리        사용 단계    용도
  ----------------- ------------ ----------------------------------------
  `opencv-python`   03, 04, 05   카메라 촬영 및 이미지 처리
  `schedule`        05           일정 간격으로 함수 자동 실행
  `Pillow`          06           이미지 변환 및 저장
  `matplotlib`      06           이미지 결과 시각화
  `ultralytics`     07           YOLO-World 자동 객체 탐지 및 라벨 생성
  `label-studio`    07           데이터 라벨링 작업 환경

------------------------------------------------------------------------

## 12. 학습 진행 순서

아래 순서로 진행하면 페이지의 학습 내용을 실제 데이터셋 제작 과정에
연결할 수 있다.

-   [ ] **01 데이터 수집:** 프로젝트에 사용할 공개 데이터셋 탐색
-   [ ] **02 데이터 수집 탐구:** 만들 서비스, 객체, 데이터 종류 및 수집
    방법 정의
-   [ ] **03 로컬 데이터 수집:** 웹캠으로 이미지 촬영 및 저장
-   [ ] **04 함수로 만들기:** 촬영 코드를 `capture_images()` 함수로 구성
-   [ ] **05 스케줄 자동 수집:** 원하는 시간 간격으로 이미지 자동 저장
-   [ ] **06 데이터 증강:** 회전, 밝기, 반전 등으로 이미지 다양화
-   [ ] **07 데이터 라벨링:** 객체 위치 및 클래스 정보 기록
-   [ ] **YOLO 데이터셋 정리:** 이미지와 라벨을 같은 파일명으로 정리
-   [ ] **학습 데이터 구성:** `train`, `val`, `test` 데이터 분리 및
    `data.yaml` 작성

------------------------------------------------------------------------

## 13. 주의사항 및 보완 사항

이 절은 웹페이지의 설명을 실제 개발·실습에 적용할 때 유의할 점을 정리한
것이다.

### 13.1 카메라 자원 관리

카메라 연결에 실패했을 때도 자원이 적절히 해제되도록 예외 처리 또는
`try/finally` 구조를 사용하는 것이 좋다. 여러 장을 촬영할 때는 매번
카메라를 새로 연결하는 방식과 한 번 연결한 뒤 반복해서 프레임을 읽는
방식의 차이도 고려한다.

### 13.2 파일명 중복

현재 예제는 초 단위 타임스탬프를 사용한다. 1초에 여러 장을 촬영하면
파일명이 중복될 수 있다. 촬영량이 많다면 밀리초 또는 UUID를 파일명에
추가하는 편이 안전하다.

### 13.3 스케줄러 동작

`schedule`은 예약된 함수를 실행하는 간단한 스케줄러다. 함수가 실행되는
동안 다음 예약 작업이 지연될 수 있다. 정밀한 실시간 수집이나 장시간
운영이 필요하다면 별도의 스레드·프로세스 관리, 로깅, 오류 복구를
고려한다.

### 13.4 데이터 증강과 라벨

객체 탐지 데이터에 회전, 크기 변경, 자르기 등 기하학적 변환을 적용하면
바운딩 박스 좌표도 함께 변경해야 한다. 이미지에만 변환을 적용하고 라벨
좌표를 그대로 두면 학습 데이터가 잘못된다.

### 13.5 자동 라벨링 검수

YOLO-World 등 자동 탐지 모델의 결과는 초안이다. 누락된 객체, 잘못된
클래스, 부정확한 박스를 사람이 검수해야 한다.

### 13.6 데이터셋 분리

동일하거나 매우 유사한 이미지가 학습 데이터와 검증 데이터에 동시에
포함되지 않도록 주의한다. 데이터 누수는 실제 성능보다 평가 점수가 높게
나타나는 원인이 될 수 있다.

### 13.7 라이선스 및 개인정보

공개 데이터, 웹캠 이미지, CCTV 영상 등을 수집할 때는 저작권, 이용 약관,
개인정보 보호, 초상권 및 촬영 장소의 관련 규정을 확인한다.

### 13.8 페이지 예제의 입력 경로

이미지 증강 예제의 이미지 경로는 실제 사용 중인 파일 경로로 바꿔야 한다.

``` python
img = Image.open("이미지_파일_경로.jpg")
```

------------------------------------------------------------------------

## 14. 참고 링크

### 웹페이지

-   [Data --- 학습
    허브](https://261207-260126-bucheon.vercel.app/data.html)

### 데이터 수집

-   [AI Hub](https://www.aihub.or.kr)
-   [CrowdHuman](https://www.crowdhuman.org)
-   [서울 열린데이터광장](https://data.seoul.go.kr)
-   [Pexels](https://www.pexels.com)
-   [EarthCam](https://www.earthcam.com)
-   [공공데이터포털](https://www.data.go.kr)
-   [Kaggle Datasets](https://www.kaggle.com/datasets)
-   [Hugging Face Datasets](https://huggingface.co/datasets)
-   [UCI Machine Learning Repository](https://archive.ics.uci.edu)
-   [Google Dataset Search](https://datasetsearch.research.google.com)
-   [Roboflow Universe](https://universe.roboflow.com)
-   [Open Images
    Dataset](https://storage.googleapis.com/openimages/web/index.html)
-   [COCO Dataset](https://cocodataset.org)
-   [ImageNet](https://www.image-net.org)

### 개발 문서 및 도구

-   [OpenCV 공식 문서](https://docs.opencv.org/)
-   [Python 공식 문서 -
    함수](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
-   [schedule 공식 문서](https://schedule.readthedocs.io/)
-   [Pillow 공식 문서](https://pillow.readthedocs.io/)
-   [LabelImg GitHub](https://github.com/HumanSignal/labelImg)
-   [Roboflow](https://roboflow.com)
-   [Label Studio](https://labelstud.io)
-   [Ultralytics YOLO 데이터셋
    문서](https://docs.ultralytics.com/datasets/detect/)

------------------------------------------------------------------------

## 문서 범위 안내

이 README는 제공된 `data.html` 페이지에서 확인할 수 있는 01\~07 단계의
텍스트, 링크, 설치 명령, 코드 예제, 표, FAQ 및 용어를 정리한 것이다.

페이지에 포함된 이미지의 시각적 세부 사항이나 입력 영역에 실제로 작성된
사용자 데이터, 웹페이지 내부에서 별도로 동작하는 스크립트 및 서버 구현은
화면 콘텐츠만으로 확인할 수 없으므로 임의로 기술하지 않았다. 외부
서비스의 데이터셋 수량·정책·라이선스는 변경될 수 있으므로 실제 이용 시
해당 서비스의 최신 안내를 확인해야 한다.
