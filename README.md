# YOLO 실습

Ultralytics YOLO11로 이미지 분류, 객체 탐지, 자세 추정, 분할을 실습한 저장소입니다.

> 모델과 사용법에 대한 자세한 내용은 [YOLO 공식 문서](https://docs.ultralytics.com/)를 참고하세요.

## 결과 이미지

| 이미지 | 모델 | 기능 | 설명 | 코드 |
| --- | --- | --- | --- | --- |
| <img src="woori/imgs/result_image.jpg" width="200" alt="분류 결과"> | `yolo11n-cls.pt` | 이미지 분류 (Classification) | 이미지 전체가 어떤 클래스인지 상위 5개 확률로 표시 | [v05_02_cls.py](woori/05_YOLO/01_basic/v05_02_cls.py) |
| <img src="woori/imgs/city_result_image_det.jpg" width="200" alt="객체 탐지 결과"> | `yolo11n.pt` | 객체 탐지 (Detection) | 자동차, 버스, 사람의 위치를 박스로 표시 | [v05b_03_det.py](woori/05_YOLO/01_basic/v05b_03_det.py) |
| <img src="woori/imgs/pose_result_image_det.jpg" width="200" alt="자세 추정 결과"> | `yolo11n-pose.pt` | 자세 추정 (Pose) | 사람의 관절 위치를 찾아 선으로 연결 | [v05b_04_pose.py](woori/05_YOLO/01_basic/v05b_04_pose.py) |
| <img src="woori/imgs/seg_result_image_det.jpg" width="200" alt="분할 결과 1"> | `yolo11n-seg.pt` | 객체 분할 (Segmentation) | 광장의 사람 영역을 픽셀 단위로 표시 | [v05_05_seg.py](woori/05_YOLO/01_basic/v05_05_seg.py) |
| <img src="woori/imgs/seg01_result_image_det.jpg" width="200" alt="분할 결과 2"> | `yolo11n-seg.pt` | 객체 분할 (Segmentation) | 시장의 사람과 가방 영역을 픽셀 단위로 표시 | [v05_05_seg.py](woori/05_YOLO/01_basic/v05_05_seg.py) |


git config --global core.autocrlf true
이 설정은 다음과 같이 동작해.
- Git에 저장할 때: LF로 변환
- Windows 작업 폴더에 가져올 때: CRLF로 변환
![잡코리아 ?](https://www.jobkorea.co.kr/Recruit/GI_Read/50483728?Oem_Code=C1&sc=225)
