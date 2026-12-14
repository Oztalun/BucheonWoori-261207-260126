# 기본 구조 — 비가 오면 우산 챙기기
is_raining = True  # 비가 오는가?

if is_raining:
    print("우산을 챙겨요!")         # True이므로 이 줄 실행
else:
    print("우산 없어도 돼요")       # False이면 실행
print("\n\n")



# elif 활용 — 오늘 기온에 따른 옷차림
temperature = 28  # 오늘 기온 (°C)

if temperature >= 30:
    print("덥다 더워~ 나시 입자")            # temperature >=30 30 이상일 경우
elif temperature >= 20:
    print("괜찮다. 반팔 입자")       # 이 줄 출력 (28 >= 20)
elif temperature >= 10:
    print("쌀쌀해, 긴팔 챙기자")        # temperature < 20 && >= 10
else:
    print("너무 추워 코트를 입자")         # temperature < 10
print("\n\n")