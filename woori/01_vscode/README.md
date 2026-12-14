# 심화_AI기반 지능형 솔루션 개발 과정 — 학습 허브

> https://261207-260126-bucheon.vercel.app/index.html
> 요약 작성일: 2026-12-07

## 개요

AI 기반 지능형 솔루션 개발 과정 수강생을 위한 올인원 학습 포털입니다. 주제별 강의 페이지, 참고 링크, 개발 환경 가이드, 진도·토큰 순위, 미니게임과 3D 체험까지 한곳에 모아 두었습니다. 메인 페이지 상단에는 "AI DEEP SOLUTION"과 "17 topics"가 표시됩니다.

## 학습 주제 메뉴

이력 · VSCode · Anaconda · Python · Data · YOLO · OpenAPI · Groq API · HuggingFace · Transformers · OCR · Streamlit · Gradio · Claude Web · CLAUDE · PROJECT

## 주요 기능

| 기능 | 설명 |
| --- | --- |
| CLAUDE 소식 | anthropic.com/news 기준, 최근 7일 신규 글은 NEW 표시 |
| CLAUDE 토큰 확인 | 로컬 `.claude` 폴더를 선택하면 Claude Code 토큰 사용량 표시 |
| 진도 순위 | 로그인 시 진도·토큰이 순위에 반영 (비로그인도 학습 가능) |
| 실시간 채팅 / 토큰 순위 | 수강생 간 실시간 소통과 순위 |
| 구글 드라이브 | 공유 폴더 링크 제공 |
| 요청 과제 | "남들보다 딱 20%만 더 — 그 차이가 실력이 됩니다" |

## 참고 자료

1. **수업 마인드셋** — 사이좋게 지내기, 개발에 집중, 호기심, 자유로운 질문, 컴퓨터 소중히, 긍정적 마인드, 천천히 나아가기, 성급하지 않기(에러는 스승)
2. **영상 링크 모음** — VISION, LLM, TOKEN, AI 모음, 바이브 코딩 웹사이트 사례(산사, 오운완 GYM, 80억 분의 1), 추가 영상
3. **Claude 관련 영상 모음** — 기초 용어, 초급, 클로드 디자인, 클로드 코워크, 고급
4. **강의 자료 모음**
   - 데이터 수집·라벨링: AIhub, Roboflow, LabelImg 등
   - YOLO·모델 학습: Ultralytics 공식 문서
   - 성능 평가: PR/ROC Curve, Confusion Matrix
   - 배포·도구: ngrok, HuggingFace, Streamlit, Twilio, Miro
   - AI 경진대회: DACON, 인공지능팩토리, AX인재전쟁
5. **개발자 꿀팁** — 린트(pylint, flake8, ruff), requirements.txt 생성(pip freeze, pipreqs, pip-compile), venv·Conda, `.env`/`.gitignore` 보안 팁
6. **AI 분류도** — AI ⊃ ML ⊃ DL 포함 관계, DL 안의 LLM · VISION · RL 구분
7. **Claude TIPS** — 안드레 카파시 인터뷰 정리 (아래 참고)
8. **스티브 잡스 격언** — 인문학과 과학기술의 교차점

## Claude TIPS: 카파시 인터뷰 핵심

- **한 줄 요약**: "Thinking은 아웃소싱 가능, Understanding은 아웃소싱 불가"
- **2025년 12월이 분기점**: 에이전트가 리서치→계획→코드→테스트→디버깅을 끝까지 수행
- **Software 1.0 → 2.0 → 3.0**: 직접 코딩 → 신경망 학습 → 프롬프트가 곧 프로그래밍
- **들쭉날쭉한 지능**: 검증 가능한 영역(수학·코드)은 강하고 상식·미학은 약함 → 인간이 루프 안에 있어야 함
- **Vibe Coding vs Agentic Engineering**: 바닥 높이기 vs 천장 확장, 책임은 여전히 본인
- **AI 네이티브 사용자**: MCP, 스킬, 슬래시 커맨드, 후크 등 풀 셋업으로 격차 발생
- **인간에게 남는 4가지**: 미학, 판단, 취향, 감독
- **LLM은 동물이 아니라 유령**: 소리치거나 협박해도 효과 없음, 단 "하지 마"는 강하게 쓸수록 잘 따름 (CLAUDE.md에 금지사항 명시)
- **에이전트 네이티브 세계**: 인프라·문서·API를 에이전트 중심으로 재설계

## GitHub 연동 가이드 (Windows)

| 단계 | 내용 |
| --- | --- |
| 1 | Git 설치 (`git --version`으로 확인) |
| 2 | 이름·이메일 등록 (`git config --global user.name / user.email`) |
| 3 | GitHub CLI 설치 (`winget install --id GitHub.cli`) |
| 4 | 인증 (`gh auth login`) |
| 5 | 프로젝트 폴더 연결 (`git init`, `git remote add origin ...`) |
| 6 | 첫 push (`git add .` → `git commit` → `git branch -M main` → `git push -u origin main`) |

이후에는 `add` → `commit` → `push`를 반복합니다.

> ⚠️ `.env` 파일은 절대 push 금지입니다. `.gitignore`에 `.env`, `__pycache__/`, `venv/`, `node_modules/` 등을 등록하세요.

## 즐길 거리

- **미니게임 5종**: 뱀 게임, 반응속도, 낙하 피하기, 에임 트레이너, 먹이 받기
- **웹 튜닝 (Spline 3D)**: 3D Robot, Typography, Cybermine, Particles, Batman Beyond
- **동반자 뽑기**: 학습 동반 캐릭터 가챠 (브론즈 콩이 40% ~ 전설 루나 0.1%, 한 번 뽑으면 변경 불가)

## 참고

메인 페이지(index.html)만 기준으로 정리했으며, 각 주제별 하위 페이지의 상세 내용은 포함되어 있지 않습니다.
