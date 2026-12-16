# 1. 라이브러리 불러오기
from transformers import pipeline          # 요약 모델 호출용
# from deep_translator import GoogleTranslator  # 2026-10-21 강의장 IP 차단으로 미사용
from deep_translator import MyMemoryTranslator  # MyMemory 번역 래퍼 → API 키 불필요

# 2. 영어 → 한국어 번역 함수 정의
# (왜) 매번 source·target 지정 반복 번거로움 → 함수로 감싸 한 줄 호출
def trans_ko_to_en(sentence):
    """_summary_

    Args:
        sentence (_type_): _description_
        
    주어진 한국어 문장을 영어로 번역하는 함수
    """
    # translated_sen = GoogleTranslator(source='en', target='ko').translate(sentence)  # 구글 버전 (차단 시 TooManyRequests)
    translated_sen = MyMemoryTranslator(source='ko-KR', target='en-US').translate(sentence)  # source 출발 / target 도착 언어 → MyMemory 서버 요청 → 한국어 문자열 반환
    # ⚠ 언어 코드는 'en-US'·'ko-KR' 형식 ('en'·'ko' 는 LanguageNotSupportedException)
    return translated_sen

# 3. 요약 파이프라인 생성
# (왜) 토크나이저·모델·후처리 직접 짜기 번거로움 → "summarization" 한 줄로 결합
summarizer = pipeline(
    "summarization",
    model="eenzeenee/t5-base-korean-summarization"   # 약 240MB 경량 영어 요약 모델
)

# 4. 요약할 영어 원문 (긴 단락)
# text = """
# 오늘 밤, 이 성에는 무언가 이상한 기운이 감돕니다. 촛불은 일렁이고, 초상화 속 인물들은 침묵에 잠겼으며, 도서관 서가 뒤편에서 누군가의 발소리가 들린 것만 같습니다. 학교 어딘가 깊은 곳에는 고대의 마법이 숨겨져 있다고들 합니다. 그것을 찾아낼 만큼 용감한 누군가를 기다리면서 말이죠. 하지만 조심하세요. 마법은 보이는 것과는 다를 때가 많습니다. 때로는 아주 작은 속삭임 하나가 엄청난 위험을 깨울 수도 있으니까요. 진실을 밝혀내려면 우리는 반드시 함께 움직여야 합니다. 지팡이를 챙기고 용기를 내세요. 그리고 무슨 일이 벌어지더라도, 그 신비로운 문만큼은 절대 열지 마세요.
# """
text = """
전 세계적인 베스트셀러 『연금술사』가 출간 25주년을 맞아 특별판으로 재탄생했습니다. 이번 판본에는 파울로 코엘료가 직접 쓴 새로운 서문이 수록되어 있습니다.
마법과 신비, 지혜와 경이로움이 어우러진 『연금술사』는 자기 발견을 향한 영감을 주는 이야기로서 현대의 고전이 되었습니다. 전 세계적으로 수백만 부가 판매되었으며, 세대를 넘어 수많은 독자의 삶을 변화시켰습니다.
파울로 코엘료의 걸작인 이 작품은 세속적인 보물을 찾아 떠나기를 갈망하는 안달루시아의 양치기 소년, 산티아고의 신비로운 여정을 그립니다. 그가 떠난 탐색의 길은 그가 상상했던 것과는 전혀 다른, 훨씬 더 큰 만족감을 주는 보물로 그를 이끕니다. 산티아고의 여정은 우리에게 마음의 소리에 귀를 기울이는 법, 기회를 알아보고 삶의 길 곳곳에 놓인 징조를 읽어내는 법, 그리고 무엇보다 자신의 꿈을 따르는 법에 관한 본질적인 지혜를 일깨워 줍니다.
"""

# 5. 요약문 생성 (T5 인코더가 문맥 압축 → 디코더가 짧은 문장 생성)
summary = summarizer(
    text,
    min_length=50,          # 최소 토큰 수
    max_length=120,          # 최대 토큰 수
    do_sample=False,        # 매번 동일 결과
)  
# 반환: [{'summary_text': str}] 리스트

# 6. 요약문 텍스트 추출
sum_text = summary[0]["summary_text"]  # 첫 결과의 'summary_text' 키 → 요약 문자열

# 7. 영어 요약문 출력
print(f"### 요약된 한국어 문장 : {sum_text} ###")

# 8. 요약문 → 한국어 번역
# (왜) T5는 영어만 잘함 → 결과를 한국어로 옮기려면 외부 번역기 결합 필수
# kr_sum_text = MyMemoryTranslator(source='en-US', target='ko-KR').translate(sum_text)   # ← 함수 안 쓰는 1줄 버전 (동일 동작)
# kr_sum_text = trans_en_to_ko(sum_text)  # 함수 호출 → 가독성 ↑, 재사용 ↑/
en_sum_text = trans_ko_to_en(sum_text)  # 함수 호출 → 가독성 ↑, 재사용 ↑

# 9. 한국어 번역문 출력
print("번역 결과:", repr(en_sum_text))
print("원본 길이:", len(sum_text))
print("번역 길이:", len(en_sum_text) if en_sum_text else 0)
"""
### 요약된 영어 문장 : a special 25th anniversary edition of the extraordinary international bestseller . includes a new Foreword by Paulo Coelho . teaches us about the essential wisdom of listening to our hearts . ###
### 번역된 한국어 문장 : "오늘 밤 이 성에는 뭔가 이상한 점이 있어요." 성의 주인이 말합니다. "진실을 밝히려면 우리가 힘을 합쳐야 해요." 그는 말합니다. 성은 성이지만, 항상 성만은 아닙니다. ###
"""