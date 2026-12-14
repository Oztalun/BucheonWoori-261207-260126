# Python — 학습 허브 요약

> https://261207-260126-bucheon.vercel.app/python.html
> 요약 작성일: 2026-12-07

## 개요

Python 기초 문법 로드맵입니다. **변수 → 연산 → 리스트 → f-string → 조건문 → 반복문 → zip → 외부 라이브러리 → 함수 → 예외 처리 → while → 파일 입출력 → 클래스 → 람다** 순서로 18개 단계로 구성되어 있고, 대부분의 단계마다 미니게임(Play)이 붙어 있습니다.

| 단계 | 주제 | 핵심 |
| --- | --- | --- |
| 01 | 변수 타입 | 9가지 기본 타입, 네이밍 규칙 |
| 02 | 기초 연산 | 산술·문자열·복합 대입 연산자 |
| 03 | 리스트 | 인덱싱, 슬라이싱, 주요 메서드 |
| 04 | f-string | 문자열 포맷 |
| 05 | 조건문 | if / elif / else |
| 06 | 반복문 for | enumerate |
| 07 | zip() | 두 리스트 묶기 |
| 08~10 | pyfiglet, termcolor | 아스키 아트, 컬러 출력 |
| 11~13 | 함수 def, return | 독스트링, 타입 힌트, print vs return |
| 14 | 예외 처리 | try / except |
| 15 | 반복문 while | break, 카운트다운 |
| 16 | 파일 입출력 | with open, 모드 |
| 17 | 클래스 | 생성자, self, 속성, 메서드 |
| 18 | 람다 | 한 줄 함수 |

---

## 01. 변수 타입

변수는 데이터를 담는 이름표 붙은 상자입니다.

| 타입 | 예시 | 쓰임 |
| --- | --- | --- |
| int | `age = 25` | 정수 |
| float | `temperature = 36.5` | 실수 |
| str | `name = "홍길동"` | 문자열 |
| bool | `is_student = True` | True / False |
| list | `fruits = ["사과", "바나나"]` | 순서 있음, 수정 가능 |
| tuple | `location = (37.56, 126.97)` | 순서 있음, 수정 불가 |
| dict | `student = {"name": "홍길동"}` | 키-값 쌍 |
| set | `lotto = {3, 12, 25}` | 중복 불가, 순서 없음 |
| NoneType | `phone = None` | 값 없음 |

```python
print(type(age))             # <class 'int'>
print(isinstance(age, int))  # True
```

**변수 이름 규칙**
- 영문자·숫자·`_`만 사용 (한글·공백·특수기호 ❌)
- 숫자로 시작 불가 (`2name` ❌ → `name2` ✅)
- 대소문자 구분 (`Age` ≠ `age`)
- 예약어 사용 불가 (`if`, `for`, `class`, `import`, `None` 등)

**자주 나는 에러 3가지**: `2score = 95`(숫자로 시작) · `user name = "AI"`(공백) · `if = 10`(예약어)

**네이밍 스타일**

| 스타일 | 용도 |
| --- | --- |
| snake_case | 변수·함수 (PEP 8 공식 권장) |
| PascalCase | 클래스 이름 |
| camelCase | JavaScript 스타일, Python에선 비권장 |

## 02. 기초 연산

```python
a = 5; b = 2
print(a + b)   # 7    덧셈
print(a - b)   # 3    뺄셈
print(a * b)   # 10   곱셈
print(a / b)   # 2.5  나눗셈
print(a // b)  # 2    몫
print(a % b)   # 1    나머지
print(a ** b)  # 25   거듭제곱

# 문자열 연산
print("hello" + "world")  # helloworld
print("hello" * 2)        # hellohello

# 복합 대입 연산자
score = 0
score += 10   # 10
score -= 3    # 7
score *= 2    # 14
score /= 2    # 7.0
```

## 03. 리스트

순서가 있고, 수정 가능하며, 중복을 허용합니다.

```python
colors = ["red", "green", "blue"]
print(colors[0])    # red
print(colors[-1])   # blue
print(colors[0:2])  # ['red', 'green']

colors[-1] = "black"        # 값 변경
colors.append("pink")       # 끝에 추가
colors.insert(0, "white")   # 특정 위치에 삽입
colors.remove("white")      # 값으로 제거

numbers = [8, 5, 3, 2, 7]
numbers.sort()              # 오름차순
numbers.sort(reverse=True)  # 내림차순
numbers.reverse()           # 순서 뒤집기
print(2 in numbers)         # True
```

## 04. f-string

Python 3.6+ 에서 사용 가능한 문자열 포맷 방식입니다.

```python
name = "King"; age = 99
print(f"저는 {name}입니다. 나이는 {age}살입니다.")

a = 5; b = 3
print(f"{a} + {b} = {a + b}")              # 5 + 3 = 8
print(f"소수점 2자리: {3.14159:.2f}")        # 3.14

# .format() 방식
print("저는 {}입니다. 나이는 {}살입니다.".format(name, age))
```

## 05. 조건문 (if / elif / else)

위에서부터 차례로 확인하고, **처음 맞는 조건 하나만** 실행합니다.

```python
temperature = 28
if temperature >= 30:
    print("덥다! 반팔 입기")
elif temperature >= 20:
    print("딱 좋아! 가볍게 입기")   # 이 줄 출력
elif temperature >= 10:
    print("쌀쌀해, 겉옷 챙기기")
else:
    print("추워! 두꺼운 코트 입기")
```

## 06. 반복문 for

```python
mixed = [1, "hello", 3.14, True]
for item in mixed:
    print(item)

# enumerate — 인덱스 + 값 동시에
for index, item in enumerate(mixed):
    print(f"index: {index}, item: {item}")
```

## 07. zip()

두 리스트를 지퍼처럼 같은 자리끼리 한 쌍으로 묶습니다.

```python
names = ["뽀삐", "초코", "쿠키"]
scores = [95, 88, 72]

for name, score in zip(names, scores):
    print(f"{name}: {score}점")

print(list(zip(names, scores)))   # [('뽀삐', 95), ('초코', 88), ('쿠키', 72)]

keys = ["이름", "나이", "직업"]
values = ["홍길동", 30, "개발자"]
print(dict(zip(keys, values)))    # {'이름': '홍길동', '나이': 30, '직업': '개발자'}
```

| 그릇 | 꺼내는 방법 |
| --- | --- |
| `list(zip(...))` | 번호로 — `pairs[0]` |
| `dict(zip(...))` | 이름표로 — `person["이름"]` |

> ⚠️ 두 리스트의 **길이가 다르면 짧은 쪽 기준**으로 끝나고, 긴 쪽의 남는 항목은 조용히 버려집니다.

## 08. pyfiglet — 아스키 아트

```bash
pip install pyfiglet
```

```python
import pyfiglet
print(pyfiglet.figlet_format("Hello"))
```

#### 바로가기

- [balena 문서 - Getting started with Nvidia Jetson Nano](https://docs.balena.io/learn/getting-started/jetson-nano)
- [ACM Queue - Long Live Software Easter Eggs!](https://queue.acm.org/doi/10.1145/3534857)


## 09. termcolor — 컬러 출력

```bash
pip install termcolor
```

```python
from termcolor import colored
# colored(문자열, 글자색, 배경색, attrs=[스타일])
print(colored("Hello", "red", "on_green", ["bold"]))
```

| 자리 | 값 |
| --- | --- |
| 글자색 | `black` `grey` `red` `green` `yellow` `blue` `magenta` `cyan` `white` (밝은 톤은 `light_` 접두어) |
| 배경색 | 글자색 앞에 `on_` (예: `on_red`) |
| 스타일 | `bold` `dark` `italic` `underline` `blink` `reverse` `concealed` `strike` (리스트로 여러 개 가능) |

> 💡 색·스타일은 터미널이 지원해야 보입니다. `blink`·`dark`·`concealed`는 무시하는 터미널이 많습니다.

## 10. pyfiglet + termcolor

```python
import pyfiglet
from termcolor import colored

py_text = pyfiglet.figlet_format("Python")
print(colored(py_text, "yellow", "on_blue", ["bold"]))
```

## 11~12. 함수 (def)

자주 쓰는 코드를 이름표 붙여 묶어 둔 재사용 상자입니다.

| 요소 | 표기 | 역할 |
| --- | --- | --- |
| 독스트링 | `"""..."""` | 함수 설명서 (역할·매개변수·반환값) |
| 매개변수 타입 힌트 | `: str` | 받을 값의 자료형 표시 |
| 반환 타입 힌트 | `-> int` | 돌려줄 값의 자료형 표시 |

```python
import pyfiglet
from termcolor import colored

def print_color_figlet(sentence: str, color: str) -> None:
    """
    입력된 문자열을 pyfiglet 으로 바꾸고 색을 입혀 출력합니다.
    매개변수: sentence (str), color (str)
    반환: None — 출력만 수행
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    print(colored(py_sentence, color))

print_color_figlet("GOOD", "red")
```

## 13. return

| | 하는 일 | 결과 재사용 |
| --- | --- | --- |
| print | 화면에 보여주기만 함 | ❌ 변수에 담으면 `None` |
| return | 결과를 바깥으로 건네줌 | ✅ 변수에 담아 재사용 |

```python
def color_figlet(sentence: str, color: str) -> str:
    py_sentence = pyfiglet.figlet_format(sentence)
    color_text = colored(py_sentence, color)
    return color_text

color_figlet("GOOD", "red")         # 아무것도 안 나옴
print(color_figlet("GOOD", "red"))  # print 로 감싸야 출력됨
```

## 14. 예외 처리 (try / except)

오류 날 수 있는 코드는 `try`, 오류 시 할 일은 `except`에 둡니다.

```python
user_input = input("미터 값을 입력해주세요: ")
try:
    meters = float(user_input)
    feet = meters * 3.28084
    print(f"{meters}m는 {feet:.2f}ft입니다.")
except ValueError:
    print("숫자를 입력해주세요.")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("0으로 나눌 수 없어요!")

try:
    result = "나이: " + 20
except TypeError:
    print("문자열과 숫자는 바로 합칠 수 없어요! str(20) 으로 변환 필요")
```

**자주 만나는 오류 6가지**

| 오류 | 언제 | 해결 |
| --- | --- | --- |
| ModuleNotFoundError | 설치 안 한 라이브러리 `import cv2` | `pip install`, 가상환경 확인 |
| FileNotFoundError | 없는 파일 열기 | 파일 이름·경로 확인 |
| KeyError | dict에 없는 키 | `person.get("주소")` |
| IndexError | 리스트 범위 밖 `nums[3]` | 번호는 0부터, 마지막은 `[-1]` |
| NameError | 없는 이름·오타 | 변수 이름 확인 |
| AttributeError | 없는 메서드 `[1, 2].push(3)` | `append` 등 맞는 이름 사용 |

**try 확장 문법**

| 문법 | 하는 일 |
| --- | --- |
| `except … as e` | 오류 메시지 받아 보기 (`print(e)`) |
| `else` | 오류가 **없을 때만** 실행 |
| `finally` | 오류가 있든 없든 **항상** 실행 (정리 작업) |
| `raise` | 직접 오류 던지기 (`raise ValueError("나이는 0 이상")`) |

## 15. 반복문 while

조건이 True인 동안 반복하고, `break`로 즉시 탈출합니다.

```python
def meters_to_feet(meters):
    return meters * 3.28084

while True:
    user_input = input("미터 값을 입력해주세요: ")
    try:
        meters = float(user_input)
        feet = meters_to_feet(meters)
        print(f"{meters}m는 {feet:.2f}ft입니다.")
        break   # 성공하면 루프 종료
    except ValueError:
        print("숫자를 입력해주세요. 다시 시도하세요.")

# 카운트다운
number = 5
while number > 0:
    print(number)
    number -= 1
print("발사!")
```

실수 패턴 두 가지:
- `float()` 없이 문자열 그대로 계산 → `TypeError` (`except ValueError`로는 못 잡음)
- `break` 없음 → 무한 반복 (`Ctrl + C`로 중지)

## 16. 파일 입출력 (with)

`with` 블록이 끝나면 파일을 자동으로 닫아줍니다. 한글이 깨지지 않도록 `encoding="utf-8"`을 명시하세요.

```python
# 쓰기 ("w") — 기존 내용을 통째로 덮어씀
with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("안녕, 파이썬!\n")

# 읽기 ("r")
with open("memo.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 이어 쓰기 ("a")
with open("memo.txt", "a", encoding="utf-8") as f:
    f.write("새로운 한 줄 추가\n")
```

| 모드 | 하는 일 | 실무 예 |
| --- | --- | --- |
| `"w"` | 새로 쓰기 (덮어쓰기) | 결과 보고서·설정 저장 |
| `"r"` | 읽기 | 설정·저장 데이터 불러오기 |
| `"a"` | 이어 쓰기 | 실행 로그 쌓기 |
| `"x"` | 새 파일 만들기 (이미 있으면 오류) | 실수로 덮어쓰기 방지 |
| `"rb"` `"wb"` | 이미지 등 바이너리 읽기·쓰기 | 이미지 복사·저장 |
| `"r+"` | 읽기와 쓰기 둘 다 | 파일 일부 수정 |

## 17. 클래스 (class)

같은 틀로 여러 개를 찍어내는 설계도(붕어빵 틀)입니다. 정보(속성)와 행동(메서드)을 한 통에 묶습니다.

```python
class Bbang:
    def __init__(self, flavor, price):   # 생성자 — 객체 생성 시 자동 실행
        self.flavor = flavor             # 속성
        self.price = price

    def introduce(self):                 # 메서드
        print(f"저는 {self.flavor} 붕어빵, {self.price}원이에요!")

red_bean = Bbang("팥", 1000)
cream = Bbang("슈크림", 1500)
red_bean.introduce()   # 저는 팥 붕어빵, 1000원이에요!
cream.introduce()      # 저는 슈크림 붕어빵, 1500원이에요!
print(cream.price)     # 1500
```

| 용어 | 설명 | 코드 |
| --- | --- | --- |
| 클래스 | 객체를 만드는 정의 | `class Bbang` |
| 생성자 | 객체 생성 시 자동 실행되어 속성 값을 넣음 | `__init__` |
| self | 만들어지는 객체 또는 메서드를 호출한 객체 자신 | `self` |
| 속성 | 객체에 저장된 값 | `self.flavor` |
| 메서드 | 클래스 안의 함수 | `introduce()` |
| 객체 | 클래스로 만든 실제 값(인스턴스) | `red_bean` |

**함수만으로 만들면 불편한 점**: 변수 폭발(100개면 변수 200개) · 묶음 표시 없음 · 정보를 매번 전달 · 속성 추가가 번거로움 · 함수와 데이터가 분리되어 추적 어려움

## 18. 람다 (lambda)

이름 없이 한 줄로 쓰는 일회용 함수입니다.

```python
# 양식: 함수명 = lambda 매개변수 : 반환값

# 일반 함수 (여러 줄)
def add(a, b):
    return a + b

# 람다 (한 줄)
add = lambda a, b: a + b
print(add(7, 3))   # 10

import pyfiglet
decorate_text = lambda text: pyfiglet.figlet_format(text)
print(decorate_text("Lambda"))
```

한두 줄로 끝나는 간단한 일은 람다, 단계가 많은 일은 일반 함수가 어울립니다.

---

## 부록: 단계별 미니게임

| 단계 | 게임 |
| --- | --- |
| 01 | 타입 상자 분류 |
| 02 | 연산 러시 |
| 03 | 인덱스 사격 |
| 04 | 출력 퀴즈쇼 |
| 05 | 분기 따라가기 |
| 06 | 출력 순서 쌓기 |
| 07 | 지퍼 짝 맞추기 |
| 11 | 버그 헌터 |
| 12~13 | None 탐지기 |
| 14 | 에러 폭탄 해체 |
| 15 | 회전목마 카운터 |
| 16 | memo.txt 시뮬레이터 |
| 17 | 붕어빵 카드 뒤집기 |
| 18 | 람다 조립 |

게임 링크는 `https://261207-260126-bucheon.vercel.app/python-XX-game.html` 형식입니다.