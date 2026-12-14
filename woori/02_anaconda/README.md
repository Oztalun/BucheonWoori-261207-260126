# Anaconda — 학습 허브 요약

> https://261207-260126-bucheon.vercel.app/anaconda.html
> 요약 작성일: 2026-12-07

## 개요

Anaconda는 Python 데이터 과학 라이브러리 관리자입니다. 프로젝트별로 독립된 "방(가상환경)"을 만들어 주기 때문에, 프로젝트끼리 라이브러리나 버전이 서로 간섭하지 않습니다.

| 집 비유 | 코딩 |
| --- | --- |
| 집 | 내 컴퓨터 |
| 방 (주방 · 거실 · 안방) | **가상환경** (프로젝트마다 하나) |
| 방마다 다른 도구 | 환경마다 다른 라이브러리 · 버전 |
| 집 관리자 | **Anaconda** |

**용어**
- **가상환경**: 프로젝트 전용으로 분리된 Python + 라이브러리 묶음
- **라이브러리**: 남이 만들어 둔 코드 묶음 (예: numpy, pandas)

참고 링크: [Anaconda 공식 사이트](https://www.anaconda.com) · [Anaconda 아카이브](https://repo.anaconda.com/archive/)

## 1. 설치하기 (Windows)

1. **다운로드**: `Anaconda3-…-Windows-x86_64.exe` (아카이브 페이지에서 받기)
2. **더블클릭**: Next → I Agree → Just Me
3. **경로**: 기본값으로 Next
4. **Add to PATH 체크** 후 Install

> ⚠️ 4단계의 **Add to PATH** 체크를 꼭 확인하세요.

**설치 확인**

```bash
conda --version
conda info
python --version
```

## 2. 가상환경 생성 & 관리

생애주기: **생성(create) → 들어가기(activate) → 작업(pip install) → 나오기(deactivate) → 삭제(env remove)**

```bash
# 생성 (기본 형식)
conda create -n 환경이름 python=3.11

# 우리 과정 환경
conda create -n bucheon python=3.11

# 활성화 / 비활성화
conda activate bucheon
conda deactivate

# 환경 목록 / 삭제
conda env list
conda env remove -n bucheon

# 버전 확인
python --version
conda --version
```

**Anaconda 유지보수**

```bash
conda info          # 현재 설치 정보
conda update conda  # conda 업데이트
conda clean --all   # 캐시·불필요한 파일 정리
```

## 3. pip 라이브러리 설치

라이브러리는 **환경을 활성화한 상태에서** `pip install`로 설치합니다.

```bash
pip install library-name
```

**고급 명령어**

```bash
pip install library1 library2 library3   # 여러 개 한 번에
pip install -r requirements.txt          # 파일에서 설치
pip install library==1.2.3               # 특정 버전
pip install --upgrade library            # 업그레이드
pip list                                 # 설치된 목록 조회
```

## 4. 환경 내보내기 & 공유

`environment.yml` 파일 하나로 팀원이 같은 환경을 그대로 복원할 수 있습니다.

흐름: **내 환경 → env export → environment.yml → 팀원에게 전달 → env create -f → 같은 환경 복원**

```bash
# 환경 내보내기
conda env export > environment.yml

# 환경 복원
conda env create -f environment.yml
```

**의존성 추출 (requirements.txt)**

```bash
pip freeze                          # 설치된 전체 목록 출력
pip freeze > requirements.txt       # 파일로 저장

# pipreqs: 실제 사용하는 의존성만 자동 추출
pip install pipreqs
pipreqs --force --savepath=requirements.txt .
```

## 한눈에 보는 치트시트

| 하고 싶은 일 | 명령어 |
| --- | --- |
| 환경 만들기 | `conda create -n bucheon python=3.11` |
| 환경 들어가기 | `conda activate bucheon` |
| 환경 나오기 | `conda deactivate` |
| 환경 목록 | `conda env list` |
| 환경 삭제 | `conda env remove -n bucheon` |
| 라이브러리 설치 | `pip install library-name` |
| 환경 공유 | `conda env export > environment.yml` |
| 환경 복원 | `conda env create -f environment.yml` |