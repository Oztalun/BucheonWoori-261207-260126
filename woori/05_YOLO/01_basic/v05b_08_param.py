from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("cls_submit/best.pt")

# 2. 클래스 목록 확인
model("happy03.jpg",
      save=True,
      conf=0.1,
    #   max_det=3,
      save_txt=True,
      visualize=True,
      
    )

# 3. 모델 추론 (파라미터 튜닝)
# model(
#     "파일(이미지, 동영상, HTTP등) 경로 입력",
#     save=True,
#     conf=0.5,            # 신뢰도 50% 이상만 탐지
#     imgsz=640,           # 추론 이미지 크기
#     max_det=1,            # 최대 1개만 탐지
#     save_crop=True,       # 탐지 영역 이미지 저장
#     save_txt=True,        # 좌표 텍스트 저장
#     save_conf=True,       # 신뢰도 저장
#     visualize=True        # 판단 근거 히트맵 저장
# )