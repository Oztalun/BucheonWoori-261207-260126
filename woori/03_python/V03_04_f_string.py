# 기존 방식 vs f-string
name = "King"
age = 99

# 기존 방식 (불편함 + 띄어쓰기 1칸 확정 고정)
print("저는", name, "입니다. 나이는", age, "살입니다.")

# f-string 방식 (권장)
print(f"저는 {name}입니다. 나이는 {age}살입니다.\n\n")



# 표현식 삽입 & 포맷 지정
a = 5
b = 3
print(f"{a} + {b} = {a + b}")                         # 5 + 3 = 8
print(f"소수점 2자리: {3.14159:.2f}\n\n")             # 3.14



# .format() 방식
# name = "King"
# age = 99

# { } 자리에 순서대로 채움
print("저는 {}입니다. 나이는 {}살입니다.".format(name, age))        #저는 King입니다. 나이는 99살입니다.