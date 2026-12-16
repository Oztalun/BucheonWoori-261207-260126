# Hugging Face 실습

모델을 내려받지 않고 API로 호출해 음성 합성, 질문 답변, 이미지 생성을 실습합니다.

| 코드 | 기능 | 모델 | 제공처 | 필요한 키 |
| --- | --- | --- | --- | --- |
| [v08_01.py](v08_01.py) | 음성 합성 | `hexgrad/Kokoro-82M` | `deepinfra` | `HF_TOKEN` |
| [v08_02_llm.py](v08_02_llm.py) | 질문 답변 | `deepseek-ai/DeepSeek-V3.2` | 자동 선택 | `HF_TOKEN` |
| [v08_03_tti.py](v08_03_tti.py) | 이미지 생성 | `black-forest-labs/FLUX.1-dev` | `fal-ai` | `HF_TOKEN` |
| [v08_04_tts.py](v08_04_tts.py) | 음성 합성 | `tts-1` | OpenAI | `OPEN_AI_TOKEN` |

## 실행 방법

1. 라이브러리를 설치합니다.

   ```bash
   pip install -r requirements.txt
   ```

2. 이 폴더에 `.env` 파일을 만들고 키를 저장합니다. `.env`는 Git에 올리지 않습니다.

   ```text
   HF_TOKEN=발급받은_토큰
   OPEN_AI_TOKEN=발급받은_키
   ```

   발급: [Hugging Face 토큰](https://huggingface.co/settings/tokens) · [OpenAI API 키](https://platform.openai.com/api-keys)

3. 이 폴더에서 실행합니다.

   ```bash
   python v08_02_llm.py
   ```

| 라이브러리 | 용도 | 사용하는 코드 |
| --- | --- | --- |
| `huggingface_hub` | Hugging Face API 호출 | `v08_01` ~ `v08_03` |
| `openai` | OpenAI API 호출 | `v08_04` |
| `python-dotenv` | `.env`의 키 읽기 | 전체 |
| `pillow` | 생성된 이미지 저장 | `v08_03` |

> 실행할 때마다 API 사용량이 차감되며, 요금이 발생할 수 있습니다.

## 공통 흐름

`v08_01`~`v08_03`은 `InferenceClient`를 만든 뒤 기능에 맞는 함수를 호출합니다. `provider`는 모델을 실행할 업체이며, 생략하면 자동으로 선택됩니다.

```python
load_dotenv()

client = InferenceClient(
    provider="fal-ai",
    api_key=os.getenv("HF_TOKEN"),
)
```

## 1. 음성 합성: `v08_01.py`

영어 문장을 음성으로 바꿔 `output/test_tts.wav`로 저장합니다. `output` 폴더가 없으면 자동으로 만듭니다.

```python
audio = client.text_to_speech(
    "what are you talking about?",
    model="hexgrad/Kokoro-82M",
)
OUTPUT_FILE.write_bytes(audio)
```

결과: [test_tts.wav](output/test_tts.wav)

## 2. 질문 답변: `v08_02_llm.py`

질문을 입력하면 답변을 출력합니다. 이전 대화는 기억하지 않습니다.

```python
completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V3.2",
    messages=[{"role": "user", "content": q}],
)
print(completion.choices[0].message.content)
```

## 3. 이미지 생성: `v08_03_tti.py`

입력한 설명으로 이미지를 만들어 `tti_{입력한 설명}_result.jpg`로 저장합니다.

```python
image = client.text_to_image(q, model="black-forest-labs/FLUX.1-dev")
image.save(f"./tti_{q}_result.jpg")
```

| `cat siamese` | `adult cat siamese` | `bengal` |
| --- | --- | --- |
| <img src="tti_cat%20siamese_result.jpg" width="250" alt="cat siamese 생성 결과"> | <img src="tti_adult%20cat%20siamese_result.jpg" width="250" alt="adult cat siamese 생성 결과"> | <img src="tti_bengal_result.jpg" width="250" alt="bengal 생성 결과"> |

설명이 파일 이름에 들어가므로 `?`, `/`, `:`처럼 Windows 파일 이름에 쓸 수 없는 문자는 입력하지 않습니다.

## 4. 음성 합성 (OpenAI): `v08_04_tts.py`

한국어 문장을 `alloy` 목소리로 읽어 `output.mp3`로 저장합니다.

```python
response = client.audio.speech.create(
    model="tts-1",
    voice="alloy",
    input="안녕하세요."
)
response.write_to_file("output.mp3")
```
