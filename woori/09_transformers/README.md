# Transformers 실습

Hugging Face 모델을 내려받아 문장을 비교, 분석, 생성, 요약합니다. 같은 기능을 `en`(영어)과 `ko`(한국어) 두 버전으로 만들었습니다.

| 기능 | 영어 | 영어 모델 | 한국어 | 한국어 모델 |
| --- | --- | --- | --- | --- |
| 1. 문장 유사도 | [v09_01](en/v09_01_sen_en_similar.py) | `all-MiniLM-L6-v2` | [v09_01](ko/v09_01_sen_kr_similar.py) | `jhgan/ko-sroberta-multitask` |
| 2. 감정 분석 | [v09_02](en/v09_02_sen_en_senti.py) | 기본 모델 (DistilBERT SST-2) | [v09_02](ko/v09_02_sen_kr_senti.py) | `tabularisai/multilingual-sentiment-analysis` |
| 3. 문장 생성 | [v09_03](en/v09_03_sen_en_generation.py) | `gpt2` | [v09_03](ko/v09_03_sen_kr_generation.py) | `skt/kogpt2-base-v2` |
| 4. 요약 | [v09_04](en/v09_04_sen_en_summary.py) | `t5-small` | [v09_04](ko/v09_04_sen_kr_summary.py) | `eenzeenee/t5-base-korean-summarization` |
| 5. 요약 + 번역 | [v09_05](en/v09_05_sen_en_summary_trans.py) | `t5-small` | [v09_05](ko/v09_05_sen_kr_summary_trans.py) | `eenzeenee/t5-base-korean-summarization` |

## 실행 방법

```bash
pip install -r requirements.txt
python en/v09_01_sen_en_similar.py
python ko/v09_01_sen_kr_similar.py
```

| 라이브러리 | 용도 | 사용하는 코드 |
| --- | --- | --- |
| `transformers` | 감정 분석, 문장 생성, 요약 | `v09_02` ~ `v09_05` |
| `sentence-transformers` | 문장 유사도 | `v09_01` |
| `deep-translator` | 번역 | `v09_05`, `ko/v09_01` |
| `torch` | 모델 실행 (코드에서 직접 불러오지는 않음) | 전체 |

- `transformers` 5.x에는 요약(`summarization`) 파이프라인이 없으므로 4.x를 사용합니다.
- 모델은 처음 실행할 때 내려받고, 이후에는 저장된 파일을 사용합니다.
- 5번의 번역은 MyMemory 서버를 이용하므로 실행할 때마다 인터넷 연결이 필요합니다. API 키는 필요 없습니다.

## 1. 문장 유사도

두 문장을 숫자 벡터로 바꾼 뒤(`encode`) 코사인 유사도를 구합니다. 1에 가까울수록 의미가 비슷하고, 0에 가까우면 관련이 없습니다.

```python
enb1 = model.encode(sen1, convert_to_tensor=True)
enb2 = model.encode(sen2, convert_to_tensor=True)
cos_sim = util.pytorch_cos_sim(enb1, enb2)
```

| 버전 | 문장 1 | 문장 2 | 유사도 |
| --- | --- | --- | --- |
| 영어 | The cat is sleeping on the sofa | Tomorrow, i have a math exam at school | 0.0208 |
| 한국어 | 고양이가 소파에서 자고있다. | 내일 학교에서 수학 시험이 있다. | -0.0514 |

## 2. 감정 분석

문장의 감정(`label`)과 확신 정도(`score`)를 출력합니다.

```python
classifier = pipeline("sentiment-analysis")
results = classifier(text)
```

| 버전 | 문장 | 결과 | 점수 |
| --- | --- | --- | --- |
| 영어 | I'm not feeling great today | NEGATIVE | 0.9997 |
| 한국어 | 나는 오늘 기분이 좋아 | Positive | 0.8426 |

영어 코드는 모델을 지정하지 않아 기본 모델을 사용합니다. 기본 모델은 영어용이라 한국어 코드에서는 다국어 모델을 지정했습니다.

## 3. 문장 생성

입력한 문장에 이어질 내용을 최대 50토큰까지 생성합니다. 실행할 때마다 결과가 달라집니다.

```python
generator = pipeline("text-generation", model="gpt2")
results = generator(q, max_new_tokens=50, num_return_sequences=1, truncation=True)
```

| 버전 | 입력 | 생성 결과 (앞부분) |
| --- | --- | --- |
| 영어 | Once upon a time | Once upon a time, I heard of some of the creatures that had invaded the world. … |
| 한국어 | 오늘 날씨가 좋아서 | 오늘 날씨가 좋아서 많이 웃었어요." … |

## 4. 요약

릴케의 시 「고요한 시간」을 요약합니다. `do_sample=False`로 설정해 매번 같은 결과가 나옵니다.

```python
summarizer = pipeline("summarization", model="t5-small")
summary = summarizer(text, min_length=50, max_length=70, do_sample=False)
```

**영어 결과**

> whoever wanders somewhere out in the world, Wanders in vain in world . Whoever dies somewhere in world, dies without cause in the night, Laughs at me . SILENT HOUR by Rainer Maria Rilke. Read for LibriVox.org .

**한국어 결과**

> 라이너 마리아 릴케의 고요한 시간은 세상 어딘가에서 누군가 운다면 아무 이유 없이 세상에서 울며 나를 위해 운다. 밤 어딘가에서 누군가 웃는다면 아무 이유 없이 밤중에 웃으며 나를 보고

영어 결과는 원문의 구절이 서로 섞였고, 한국어 결과는 문장 중간에서 끊겼습니다.

## 5. 요약 + 번역

글을 요약한 뒤 `MyMemoryTranslator`로 번역합니다. 언어 코드는 `en`, `ko`가 아니라 `en-US`, `ko-KR` 형식으로 씁니다.

```python
MyMemoryTranslator(source='en-US', target='ko-KR').translate(sentence)  # en: 영어 → 한국어
MyMemoryTranslator(source='ko-KR', target='en-US').translate(sentence)  # ko: 한국어 → 영어
```

**영어 버전: 영어 요약 → 한국어 번역**

> "there is something strange about this castle tonight," says the castle's owner . "if we are going to find the truth, we must stick together," he says . the castle is a castle, but it's not always the castle .
>
> "오늘 밤 이 성에는 뭔가 이상한 점이 있어요." 성의 주인이 말합니다. "진실을 밝히려면 우리가 힘을 합쳐야 합니다." 그가 말합니다. 성은 성이지만, 항상 성은 아닙니다.

**한국어 버전: 한국어 요약 → 영어 번역**

> 연금술사는 자기 발견을 향한 영감을 주는 이야기로서 현대의 고전이 되었고 전 세계적으로 수백만 부가 판매되었으며 세대를 넘어 수많은 독자의 삶을 변화시켰다.
>
> The Alchemist has become a modern classic as an inspiring story of self-discovery, selling millions of copies worldwide and transforming the lives of countless readers across generations.
