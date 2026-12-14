import pyfiglet
# 일반 함수 — 여러 줄 레시피
# def add(a, b):
#     return a + b


# 람다 함수 — 한 줄 포스트잇
# add = lambda a, b: a + b

# print(add(7, 3))  # 10
# print(add(10, 3))  # 13

# def decorate_text(text):
#     return pyfiglet.figlet_format(text)

decorate_text = lambda text : pyfiglet.figlet_format(text)

print(decorate_text("dlkfsjadlk"))