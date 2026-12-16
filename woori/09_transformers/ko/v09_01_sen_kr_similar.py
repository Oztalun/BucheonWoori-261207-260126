# 1. 라이브러리 불러오기
from sentence_transformers import SentenceTransformer, util
from deep_translator import MyMemoryTranslator  # MyMemory 번역 래퍼 → API 키 불필요

def trans_en_to_ko(sentence):
    """_summary_

    Args:
        sentence (_type_): _description_
        
    주어진 영어 문장을 한국어로 번역하는 함수
    """
    # translated_sen = GoogleTranslator(source='en', target='ko').translate(sentence)  # 구글 버전 (차단 시 TooManyRequests)
    translated_sen = MyMemoryTranslator(source='ko-KR', target='').translate(sentence)  # source 출발 / target 도착 언어 → MyMemory 서버 요청 → 한국어 문자열 반환
    # ⚠ 언어 코드는 'en-US'·'ko-KR' 형식 ('en'·'ko' 는 LanguageNotSupportedException)
    return translated_sen

# 2. 사전 학습 모델 로드
model = SentenceTransformer("jhgan/ko-sroberta-multitask")

# 3-1. 비교할 두 문장 정의 (의미가 유사한 문장 예시)



# 3. 비교할 두 문장 정의(의미가 완전히 다른 문장 예시)
sen1 = "고양이가 소파에서 자고있다."
sen2 = "내일 학교에서 수학 시험이 있다."
# 두 문장의 유사도 : -0.0514

# 4. 문장 -> 숫자 형태로 변경 (인코딩)
enb1 = model.encode(sen1, convert_to_tensor=True)
enb2 = model.encode(sen2, convert_to_tensor=True)


# 5. 두 좌표 유사도 측정
cos_sim = util.pytorch_cos_sim(enb1, enb2)
# -1 : 완전히 반대
# 0 : 의미 무관
# 1 : 완전히 동일 의미


# 6. 결과 출력
print(f"두 문장의 유사도 : {cos_sim.item():.4f}")
