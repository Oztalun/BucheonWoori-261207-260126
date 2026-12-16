# Groq 실습

Groq API로 `openai/gpt-oss-20b` 모델을 호출하고, 이전 대화를 기억하는 챗봇을 만듭니다.

| 코드 | 내용 | 대화 기억 | 시스템 프롬프트 |
| --- | --- | --- | --- |
| [v07_02_basic_call.py](v07_02_basic_call.py) | 질문 한 번 보내고 답변 출력 | X | X |
| [v07_03_chatbot_1.py](v07_03_chatbot_1.py) | 기본 챗봇 | O | X |
| [v07_03_chatbot_2.py](v07_03_chatbot_2.py) | 역할과 말투를 정한 챗봇 | O | O |

## 실행 방법

1. 라이브러리를 설치합니다.

   ```bash
   pip install -r requirements.txt
   ```

2. [Groq Console](https://console.groq.com/keys)에서 API 키를 발급받아 이 폴더의 `.env`에 저장합니다. `.env`는 Git에 올리지 않습니다.

   ```text
   GROQ_API_KEY=발급받은_키
   ```

3. 코드를 실행합니다. 챗봇은 `exit`를 입력하면 종료됩니다.

   ```bash
   python v07_03_chatbot_2.py
   ```

| 라이브러리 | 용도 | 사용하는 코드 |
| --- | --- | --- |
| `groq` | Groq API 호출 | 전체 |
| `python-dotenv` | `.env`의 키 읽기 | 전체 |
| `termcolor` | 글자 색상 | `v07_02`, `v07_03_chatbot_2` |
| `pyfiglet` | 시작 화면 아스키 아트 | `v07_03_chatbot_2` |

`v07_03_chatbot_1`은 `termcolor`와 `pyfiglet`을 불러오기만 하고 사용하지는 않습니다.

## 1. 기본 호출: `v07_02_basic_call.py`

`.env`의 키로 클라이언트를 만들고 질문을 보냅니다. 답변은 `choices[0].message.content`에 들어 있으며, 파란색으로 출력합니다.

```python
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

res = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "한 문장으로 자기소개 해줘"}],
)
print(res.choices[0].message.content)
```

## 2. 챗봇: `v07_03_chatbot_1.py`

모델은 이전 대화를 스스로 기억하지 못합니다. 그래서 질문과 답변을 `messages`에 계속 쌓고, 매번 전체 기록을 함께 보냅니다.

```python
messages.append({"role": "user", "content": q})            # 내 질문 추가
res = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,                                     # 전체 기록 전달
)
answer = res.choices[0].message.content
messages.append({"role": "assistant", "content": answer})  # AI 답변 추가
```

| role | 의미 |
| --- | --- |
| `system` | AI의 역할과 답변 규칙 |
| `user` | 사용자의 질문 |
| `assistant` | AI의 답변 |

대화 기록은 프로그램을 종료하면 사라지며, 대화가 길어질수록 토큰 사용량이 늘어납니다.

## 3. 챗봇 개선: `v07_03_chatbot_2.py`

챗봇 1에 세 가지를 추가했습니다.

- **시스템 프롬프트**: 친절한 AI 전문가 역할로, 한국어로 짧게 답하고 모르는 것은 모른다고 답하게 합니다.
- **`temperature=0.7`**: 값이 높을수록 더 다양한 답이 나옵니다.
- **시작 화면**: `WELCOME`을 파란색 아스키 아트로 출력합니다.
