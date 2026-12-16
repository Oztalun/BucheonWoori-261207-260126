from transformers import pipeline

# 1. 텍스트 생성 파이프라인 생성
summarizer = pipeline("summarization", model="eenzeenee/t5-base-korean-summarization")


# 2. 요약할 원문
text = """
 라이너 마리아 릴케의 〈고요한 시간〉. 낭독: 앨런 로리(LibriVox.org). 세상 어딘가에서 누군가 운다면, 아무런 이유 없이 세상에서 울며, 나를 위해 운다. 밤 어딘가에서 누군가 웃는다면, 아무런 이유 없이 밤중에 웃으며, 나를 보고 웃는다. 세상 어딘가에서 누군가 헤맨다면, 헛되이 세상 속을 헤매며, 나를 향해 헤맨다. 세상 어딘가에서 누군가 죽어간다면, 아무런 이유 없이 세상에서 죽어가며, 나를 바라본다.
"""


# 3. 요약 실행
summary = summarizer(
    text,
    min_length=50,          # 최소 토큰 수
    max_length=70,          # 최대 토큰 수
    do_sample=False,        # 매번 동일 결과
)


# 4. 결과 출력
result = summary[0]["summary_text"]
print(f"결과 : \n{result}")

