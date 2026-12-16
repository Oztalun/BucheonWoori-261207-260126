# AI 기반 지능형 솔루션 개발 과정 실습

Python 기초부터 YOLO, OpenAPI, LLM API, Transformers, OCR까지 수업 실습 코드를 정리한 저장소입니다.

## 목차

| 장 | 주제 | 내용 |
| --- | --- | --- |
| 01 | [VSCode](woori/01_vscode/README.md) | 학습 허브 요약, GitHub 연동 |
| 02 | [Anaconda](woori/02_anaconda/README.md) | 가상환경과 패키지 관리 |
| 03 | [Python](woori/03_python/README.md) | 기초 문법 |
| 04 | [Data](woori/04_python/README.md) | 웹캠 촬영, 자동 수집, 증강, 라벨링 |
| 05 | [YOLO](#05-yolo) | 분류, 탐지, 자세, 분할, 영상 분석 |
| 06 | [OpenAPI](#06-openapi) | ITS 교통 CCTV 조회와 YOLO 연동 |
| 07 | [Groq](#07-groq) | LLM 호출과 챗봇 |
| 08 | [Hugging Face](#08-hugging-face) | LLM, 이미지 생성, 음성 합성 API |
| 09 | [Transformers](#09-transformers) | 유사도, 감정 분석, 생성, 요약, 번역 |
| 10 | [OCR](#10-ocr) | 이미지 속 글자 인식 |

## 설치

```bash
conda create -n bucheon python=3.11
conda activate bucheon
pip install -r requirements.txt
```

- NVIDIA GPU를 쓰려면 [PyTorch 안내](https://pytorch.org/get-started/locally/)에 따라 CUDA용 `torch`, `torchvision`을 먼저 설치합니다.
- OCR 실습에는 [Tesseract](https://github.com/UB-Mannheim/tesseract/wiki) 프로그램과 한국어(`kor`) 데이터가 필요합니다.
- API 키는 실습 폴더의 `.env`에 저장하며, 이 파일은 Git에 올리지 않습니다.

| 파일 | 필요한 키 |
| --- | --- |
| `woori/05_YOLO/02_advance/.env` | `ALARM_FROM_EMAIL`, `ALARM_APP_PASSWORD`, `ALARM_TO_EMAIL` |
| `woori/06_openapi/.env` | `ITS_API_KEY` |
| `woori/07_groq/.env` | `GROQ_API_KEY` |
| `woori/08_huggingface/.env` | `HF_TOKEN`, `OPEN_AI_TOKEN` |

파일을 상대 경로로 읽으므로 **해당 파일이 있는 폴더에서 실행**합니다. 단, `v05b_02`~`v05b_05`는 `woori` 폴더에서 실행합니다.

```bash
cd woori
python 05_YOLO/01_basic/v05b_03_det.py
```

## 05. YOLO

모델과 사용법은 [Ultralytics 공식 문서](https://docs.ultralytics.com/)를 참고하세요.

### 기본 (`01_basic`)

| 결과 | 모델 | 기능 | 설명 | 코드 |
| --- | --- | --- | --- | --- |
| <img src="woori/imgs/result_image.jpg" width="200" alt="분류 결과"> | `yolo11n-cls.pt` | 분류 | 이미지 전체의 클래스를 상위 5개 확률로 표시 | [v05b_02_cls.py](woori/05_YOLO/01_basic/v05b_02_cls.py) |
| <img src="woori/imgs/city_result_image_det.jpg" width="200" alt="객체 탐지 결과"> | `yolo11n.pt` | 탐지 | 자동차, 버스, 사람의 위치를 박스로 표시 | [v05b_03_det.py](woori/05_YOLO/01_basic/v05b_03_det.py) |
| <img src="woori/imgs/pose_result_image_det.jpg" width="200" alt="자세 추정 결과"> | `yolo11n-pose.pt` | 자세 추정 | 사람의 관절을 찾아 선으로 연결 | [v05b_04_pose.py](woori/05_YOLO/01_basic/v05b_04_pose.py) |
| <img src="woori/imgs/seg_result_image_det.jpg" width="200" alt="광장 분할 결과"> | `yolo11n-seg.pt` | 분할 | 광장의 사람 영역을 픽셀 단위로 표시 | [v05b_05_seg.py](woori/05_YOLO/01_basic/v05b_05_seg.py) |
| <img src="woori/imgs/seg01_result_image_det.jpg" width="200" alt="시장 분할 결과"> | `yolo11n-seg.pt` | 분할 | 시장의 사람과 가방 영역을 픽셀 단위로 표시 | [v05b_05_seg.py](woori/05_YOLO/01_basic/v05b_05_seg.py) |

| 코드 | 내용 |
| --- | --- |
| [v05b_06_model_.py](woori/05_YOLO/01_basic/v05b_06_model_.py) | 분류 모델 학습과 주요 학습 옵션 |
| [v05b_07_save.py](woori/05_YOLO/01_basic/v05b_07_save.py) | `save=True`로 결과 저장 |
| [v05b_08_param.py](woori/05_YOLO/01_basic/v05b_08_param.py) | 직접 학습한 표정 분류 모델로 추론 옵션 실습 |
| [v05b_09_class.py](woori/05_YOLO/01_basic/v05b_09_class.py) | 사람과 자동차만 탐지 |
| [v05b_10_stream.py](woori/05_YOLO/01_basic/v05b_10_stream.py) | CCTV 스트림 재생 |
| [v05b_11_stream_yolo.py](woori/05_YOLO/01_basic/v05b_11_stream_yolo.py) | CCTV 스트림 실시간 탐지 |
| [v05b_12_puttext.py](woori/05_YOLO/01_basic/v05b_12_puttext.py) | 탐지 수에 따라 safe / warning / danger 표시 |
| [collect_face_dataset.py](woori/05_YOLO/01_basic/collect_face_dataset.py) | 표정(Sad / Normal / Happy) 데이터셋 수집과 분할 |

### 심화 (`02_advance`)

01~06번의 자세한 설명은 [심화 README](woori/05_YOLO/02_advance/README.md)에 있습니다.

| 코드 | 내용 | 사용 API |
| --- | --- | --- |
| [v05a_01_Track.py](woori/05_YOLO/02_advance/v05a_01_Track.py) | 객체 추적 | `YOLO.track()` |
| [v05a_02_Heatmap.py](woori/05_YOLO/02_advance/v05a_02_Heatmap.py) | 누적 히트맵 | `solutions.Heatmap` |
| [v05a_03_alaram.py](woori/05_YOLO/02_advance/v05a_03_alaram.py) | 차량 감지 이메일 알림 | `solutions.SecurityAlarm` |
| [v05a_04_blur.py](woori/05_YOLO/02_advance/v05a_04_blur.py) | 객체 블러 | `solutions.ObjectBlurrer` |
| [v05a_05_distance.py](woori/05_YOLO/02_advance/v05a_05_distance.py) | 두 객체 간 픽셀 거리 | `solutions.DistanceCalculation` |
| [v05a_06_distance_status.py](woori/05_YOLO/02_advance/v05a_06_distance_status.py) | 거리 기반 상태 분류 | `solutions.DistanceCalculation` |
| [v05a_07_region.py](woori/05_YOLO/02_advance/v05a_07_region.py) | 구역별 객체 수 | `solutions.RegionCounter` |
| [v05a_08_get_region.py](woori/05_YOLO/02_advance/v05a_08_get_region.py) | 마우스 클릭으로 구역 좌표 얻기 | OpenCV |
| [v05a_09_InAndOut.py](woori/05_YOLO/02_advance/v05a_09_InAndOut.py) | 선을 지나는 객체의 In / Out 집계 | `solutions.ObjectCounter` |
| [v05a_10_sahi_img.py](woori/05_YOLO/02_advance/v05a_10_sahi_img.py) | SAHI 예제 이미지 내려받기 | `sahi` |
| [v05a_11_sahi_basic.py](woori/05_YOLO/02_advance/v05a_11_sahi_basic.py) | 기본 추론 (비교용) | `get_prediction` |
| [v05a_12_sahi_slice.py](woori/05_YOLO/02_advance/v05a_12_sahi_slice.py) | 슬라이스 추론, 겹침 0.5 ([0.2 버전](woori/05_YOLO/02_advance/v05a_12_sahi_slice_test.py)) | `get_sliced_prediction` |
| [v05a_13_speed.py](woori/05_YOLO/02_advance/v05a_13_speed.py) | 차량 속도 추정 | `solutions.SpeedEstimator` |
| [v05a_14_sam.py](woori/05_YOLO/02_advance/v05a_14_sam.py) | SAM 분할과 추론 시간 측정 | `SAM` |
| [v05a_15_fastsam.py](woori/05_YOLO/02_advance/v05a_15_fastsam.py) | 텍스트 프롬프트로 분할 | `FastSAM` |
| [v05a_18_search.py](woori/05_YOLO/02_advance/v05a_18_search.py) | 이미지 검색 웹앱 | `solutions.SearchApp` |
| [v05a_19_streamlit.py](woori/05_YOLO/02_advance/v05a_19_streamlit.py) | 추론 웹앱 (`streamlit run v05a_19_streamlit.py`) | `solutions.Inference` |

| SAM | FastSAM (`"white color dog"`) |
| --- | --- |
| <img src="woori/05_YOLO/02_advance/runs/segment/predict/sam.jpg" width="300" alt="SAM 분할 결과"> | <img src="woori/05_YOLO/02_advance/fastsam_result.jpg" width="300" alt="FastSAM 분할 결과"> |

> CCTV 스트림 주소는 만료될 수 있습니다. 영상이 열리지 않으면 새 주소로 바꿔 주세요.

## 06. OpenAPI

[국가교통정보센터(ITS)](https://www.its.go.kr/) API로 CCTV 영상 주소를 받아 YOLO로 탐지합니다. 인증키는 `.env`의 `ITS_API_KEY`에 저장합니다.

| 코드 | 내용 |
| --- | --- |
| [v06_01_openapi.py](woori/06_openapi/v06_01_openapi.py) | 요청 주소 형식 확인 |
| [v06_02_openapi.py](woori/06_openapi/v06_02_openapi.py) | API 요청 후 JSON을 데이터프레임으로 변환 |
| [v06_03_openapi.py](woori/06_openapi/v06_03_openapi.py) | CCTV 주소를 반환하는 `its_cctv()` 함수 |
| [v06_04_openapi.py](woori/06_openapi/v06_04_openapi.py) | CCTV 영상 실시간 탐지 |

## 07. Groq

`openai/gpt-oss-20b` 모델을 사용합니다.

| 코드 | 내용 |
| --- | --- |
| [v07_02_basic_call.py](woori/07_groq/v07_02_basic_call.py) | 기본 호출 |
| [v07_03_chatbot_1.py](woori/07_groq/v07_03_chatbot_1.py) | 이전 대화를 기억하는 챗봇 (`exit`로 종료) |
| [v07_03_chatbot_2.py](woori/07_groq/v07_03_chatbot_2.py) | 시스템 프롬프트와 `temperature` 적용 |

## 08. Hugging Face

| 코드 | 내용 | 모델 |
| --- | --- | --- |
| [v08_01.py](woori/08_huggingface/v08_01.py) | 음성 합성 | `hexgrad/Kokoro-82M` |
| [v08_02_llm.py](woori/08_huggingface/v08_02_llm.py) | 질문 답변 | `deepseek-ai/DeepSeek-V3.2` |
| [v08_03_tti.py](woori/08_huggingface/v08_03_tti.py) | 이미지 생성 | `black-forest-labs/FLUX.1-dev` |
| [v08_04_tts.py](woori/08_huggingface/v08_04_tts.py) | 음성 합성 (OpenAI API) | `tts-1` |

이미지 생성 결과 (프롬프트: `cat siamese`)

<img src="woori/08_huggingface/tti_cat%20siamese_result.jpg" width="300" alt="cat siamese 프롬프트로 생성한 이미지">

## 09. Transformers

모델을 내려받아 로컬에서 실행합니다. 번역은 MyMemory 서버를 이용하므로 인터넷 연결이 필요합니다.

| 기능 | 영어 | 영어 모델 | 한국어 | 한국어 모델 |
| --- | --- | --- | --- | --- |
| 문장 유사도 | [en/v09_01](woori/09_transformers/en/v09_01_sen_en_similar.py) | `all-MiniLM-L6-v2` | [ko/v09_01](woori/09_transformers/ko/v09_01_sen_kr_similar.py) | `jhgan/ko-sroberta-multitask` |
| 감정 분석 | [en/v09_02](woori/09_transformers/en/v09_02_sen_en_senti.py) | 파이프라인 기본 모델 | [ko/v09_02](woori/09_transformers/ko/v09_02_sen_kr_senti.py) | `tabularisai/multilingual-sentiment-analysis` |
| 문장 생성 | [en/v09_03](woori/09_transformers/en/v09_03_sen_en_generation.py) | `gpt2` | [ko/v09_03](woori/09_transformers/ko/v09_03_sen_kr_generation.py) | `skt/kogpt2-base-v2` |
| 요약 | [en/v09_04](woori/09_transformers/en/v09_04_sen_en_summary.py) | `t5-small` | [ko/v09_04](woori/09_transformers/ko/v09_04_sen_kr_summary.py) | `eenzeenee/t5-base-korean-summarization` |
| 요약 + 번역 | [en/v09_05](woori/09_transformers/en/v09_05_sen_en_summary_trans.py) | `t5-small` | [ko/v09_05](woori/09_transformers/ko/v09_05_sen_kr_summary_trans.py) | `eenzeenee/t5-base-korean-summarization` |

## 10. OCR

Tesseract 경로는 `C:/Program Files/Tesseract-OCR/tesseract.exe`로 지정되어 있습니다.

| 코드 | 내용 | 언어 |
| --- | --- | --- |
| [v10_02_ocr_img.py](woori/10_ocr/v10_02_ocr_img.py) | 영어 이미지 인식 | `eng` |
| [v10_03_ocr_kor.py](woori/10_ocr/v10_03_ocr_kor.py) | 한국어와 영어 이미지 인식 | `eng+kor` |

## 메모

**Windows 줄바꿈 설정**: `git config --global core.autocrlf true`

- Git에 저장할 때: LF로 변환
- Windows 작업 폴더에 가져올 때: CRLF로 변환

[잡코리아 채용 공고](https://www.jobkorea.co.kr/Recruit/GI_Read/50483728?Oem_Code=C1&sc=225)
