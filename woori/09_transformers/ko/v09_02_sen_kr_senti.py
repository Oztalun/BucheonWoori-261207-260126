from transformers import pipeline

# 1. 감정 분석 파이프라인 생성
classifier = pipeline("sentiment-analysis", model = "tabularisai/multilingual-sentiment-analysis")


# 2. 분석할 문장 입력
text = "나는 오늘 기분이 좋아"
# 감정 분석 결과 : POSITIVE
# 감정 분석 점수 : 0.9999
# text = "나는 오늘 기분이 좋지 않아."
# 감정 분석 결과 : NEGATIVE
# 감정 분석 점수 : 0.9997


# 3. 감정 추론
results = classifier(text)


# 4. 결과 확인
print(f"감정 분석 결과 : {results[0]['label']}\n감정 분석 점수 : {results[0]['score']:.4f}")