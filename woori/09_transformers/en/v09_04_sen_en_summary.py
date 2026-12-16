from transformers import pipeline

# 1. 텍스트 생성 파이프라인 생성
summarizer = pipeline("summarization", model="t5-small")


# 2. 요약할 원문
text = """
 SILENT HOUR by Rainer Maria Rilke. Read for LibriVox.org by Alan Lawley. Whoever weeps somewhere out in the world, weeps without cause in the world, weeps over me, Whoever laughs somewhere out in the night, Laughs without cause in the night, Laughs at me. Whoever wanders somewhere in the world, Wanders in vain in the world, Wanders to me.Whoever dies somewhere in the world, Dies without cause in the world, Looks at me.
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

