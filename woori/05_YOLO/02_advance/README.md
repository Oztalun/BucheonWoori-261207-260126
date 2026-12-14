# YOLO Advance: 영상 분석 예제 요약

YOLO11과 Ultralytics Solutions로 영상 속 객체를 추적하고 활용하는 예제 6개입니다.

## 한눈에 보기

| 파일 | 기능 | 사용 API | 입력 | 모델 | 종료 키 |
|---|---|---|---|---|---|
| `v05a_01_Track.py` | 객체 추적 | `YOLO.track()` | 부천 CCTV 스트림 | `yolo11n.pt` | `q` |
| `v05a_02_Heatmap.py` | 누적 히트맵 | `solutions.Heatmap` | 부천 CCTV 스트림 | `yolo11n.pt` | `;` |
| `v05a_03_alaram.py` | 차량 감지 이메일 알림 | `solutions.SecurityAlarm` | 교통 CCTV 스트림 | `yolo11n.pt` | `;` |
| `v05a_04_blur.py` | 얼굴 블러 | `solutions.ObjectBlurrer` | `people_blur.mp4` | `yolov11n-face.pt` | `;` |
| `v05a_05_distance.py` | 두 객체 간 픽셀 거리 | `solutions.DistanceCalculation` | `people_distance.mp4` | `yolo11n.pt` | `;` |
| `v05a_06_distance_status.py` | 거리 기반 상태 분류 | `solutions.DistanceCalculation` | `distance_status.mp4` | `yolo11n.pt` | `;` |

## 실행 방법

```bash
pip install ultralytics opencv-python lap
python v05a_01_Track.py
```

- 확인한 환경: Python 3.11, ultralytics 8.4.231, opencv-python 5.1.0
- 모델과 영상을 상대 경로로 읽으므로 이 폴더에서 실행합니다.
- 종료 키는 영상 창을 선택한 상태에서 누릅니다.

## 공통 흐름

1. `cv2.VideoCapture`로 영상 열기
2. 모델 또는 Solution 객체 생성
3. 반복문에서 프레임을 읽고 추론
4. `cv2.imshow`로 결과 표시 (`YOLO`는 `results[0].plot()`, Solutions는 `results.plot_im`)
5. 종료 키를 누르거나 영상이 끝나면 `release()`, `destroyAllWindows()`

## 파일별 설명

### 1. 객체 추적: `v05a_01_Track.py`
- `persist=True`로 이전 프레임의 추적 정보를 유지해 같은 객체에 같은 ID를 이어 줍니다.
- `conf=0.4`로 신뢰도 0.4 미만의 탐지를 제외합니다.

### 2. 히트맵: `v05a_02_Heatmap.py`
- 객체가 머문 위치를 누적해 `COLORMAP_MAGMA` 색상으로 원본에 겹쳐 표시합니다.
- `show=False`로 내장 창을 끄고 직접 창을 띄웁니다.

### 3. 이메일 알림: `v05a_03_alaram.py`
- `classes=[2]`(자동차)만 감지하고, 한 프레임에 `records=5`대 이상이면 해당 화면을 첨부해 메일을 보냅니다.
- Gmail SMTP로 인증하며, 메일은 실행당 한 번만 발송을 시도합니다.

### 4. 얼굴 블러: `v05a_04_blur.py`
- 얼굴 전용 모델로 얼굴(`classes=[0]`)을 찾아 흐리게 처리합니다.
- `blur_ratio=0.8`은 내부에서 80픽셀 커널로 변환됩니다.
- `8`/`2` 키로 강도를 조절하려는 코드가 있으나 현재는 오류가 납니다(아래 참고).

### 5. 거리 측정: `v05a_05_distance.py`
- 객체 두 개를 **좌클릭**으로 선택하면 중심점 사이의 픽셀 거리를 표시하고, **우클릭**으로 해제합니다.

### 6. 거리 상태 분류: `v05a_06_distance_status.py`
- 사람(0)과 자동차(2)만 대상으로 하며, 선택한 두 객체의 `픽셀 거리 / 250`을 미터로 간주해 터미널에 출력합니다.

| 환산 거리 | 픽셀 거리 | 상태 |
|---|---|---|
| 0.5m 미만 | 125px 미만 | `danger` |
| 0.5m 이상 1.5m 미만 | 125px 이상 375px 미만 | `warning` |
| 1.5m 이상 | 375px 이상 | `safe` |

## 개선이 필요한 부분

| 우선순위 | 위치 | 문제 | 해결 방법 |
|---|---|---|---|
| 높음 | `v05a_03_alaram.py:8-10` | 이메일 주소와 앱 비밀번호가 코드에 노출됨 | 앱 비밀번호를 폐기 후 재발급하고 환경 변수로 분리 |
| 높음 | `v05a_04_blur.py:34,37` | 내부 값은 정수 80인데 0.1을 더하거나 빼 실수가 되며, 이후 얼굴을 블러할 때 `cv2.blur` 오류로 종료됨 | 정수로 10씩 조절하고 최솟값을 1로 제한 |
| 중간 | `v05a_04_blur.py:33,36,41` | 프레임당 `waitKey`를 여러 번 호출해 키 입력을 놓칠 수 있음 | 한 번만 호출해 변수에 저장 후 비교 |
| 중간 | `v05a_01`, `02`, `03` | 스트림 URL이 만료되거나 바뀌면 열리지 않을 수 있음 | 최신 URL로 교체하고 `isOpened()` 실패 시 안내 출력 |
| 낮음 | `v05a_06_distance_status.py:28` | 250px = 1m는 고정값이라 원근이 반영되지 않아 실제 거리와 다름 | 카메라 보정 또는 기준 물체로 환산 |
| 낮음 | `v05a_02_Heatmap.py:30` | 종료 키는 `;`인데 "q키"라고 출력됨 | 안내 문구 수정 |

블러 강도 조절 수정 예시:

```python
key = cv2.waitKey(1) & 0xFF
if key == ord('8'):
    blurer.blur_ratio += 10
elif key == ord('2'):
    blurer.blur_ratio = max(1, blurer.blur_ratio - 10)
elif key == ord(';'):
    break
```
