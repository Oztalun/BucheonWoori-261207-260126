def meters_to_feet(meters: float) -> float:
    return meters * 3.28084

while True:
    user_input = input("미터 값을 입력해주세요: ")
    try:
        meter = float(user_input)            # float() 없이 문자열 그대로
        feet = meters_to_feet(meter)  # TypeError!
        print(f"{meter}m는 {feet:.2f}ft입니다.\n")
        break
    except ValueError:
        print("숫자를 입력해주세요. 다시 시도하세요.")
    except TypeError:
        print("float 안바꾸기")