# 기본 — 두 리스트 같이 돌리기
names = ["뽀삐", "초코", "쿠키"]
scores = [95, 88, 72]

for name, score in zip(names, scores):
    print(f"{name}: {score}점")
print("\n\n")
# 출력:
# 뽀삐: 95점
# 초코: 88점
# 쿠키: 72점

# for문 없이 ① — list(zip(...)) 결과 한 번에 받기
pairs = list(zip(names, scores))
print(pairs)
print("\n\n")
# [('뽀삐', 95), ('초코', 88), ('쿠키', 72)]




# for문 없이 ② — dict(zip(...)) 한 줄에 딕셔너리 만들기
keys = ["이름", "나이", "직업"]
values = ["홍길동", 30, "개발자"]

person = dict(zip(keys, values))
print(person)
# {'이름': '홍길동', '나이': 30, '직업': '개발자'}