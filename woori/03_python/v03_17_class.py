# class Bbang:                             # 클래스 정의 — 붕어빵 설계도(틀)
#     def __init__(self, flavor:str, price:int):   # 생성자 — 객체 생성 시 자동 실행
#         self.flavor = flavor             # 속성 flavor(맛) 저장
#         self.price = price               # 속성 price(가격) 저장

#     def introduce(self):                 # 메서드 정의 — 자기소개
#         print(f"저는 {self.flavor} 붕어빵, {self.price}원이에요!")
    
#     def increasePrice(self, increase_price:int):
#         self.price += increase_price
#         print(f"{self.flavor} 붕어빵의 가격이 {increase_price}원 만큼 올라서 {self.price}원으로 올랐습니다!")
    
#     def discount(self, DCPrice:int):
#         self.price -= DCPrice
#         print(f"{DCPrice}원 할인해서 {self.price}원입니다.")

# # 객체 생성 — 같은 틀로 붕어빵 두 개 만들기
# red_bean = Bbang("팥", 1000)
# cream = Bbang("슈크림", 1500)

# # print("속성 접근. price  : " + str(cream.price))    # 속성 접근 — 1500
# # print("속성 접근. flavor : " + cream.flavor)    # 속성 접근 — 슈크림
# red_bean.introduce()            # 메서드 호출 — 저는 팥 붕어빵, 1000원이에요!
# cream.introduce()               # 메서드 호출 — 저는 슈크림 붕어빵, 1500원이에요!
# # 솔직히 슈크림이 더 비싼데....?
# cream.increasePrice(500)        # 슈크림 붕어빵의 가격이 500원 만큼 올라서 2000원으로 올랐습니다!
# print("속성 접근. price  : " + str(cream.price))    # 속성 접근 — 1500
# print("속성 접근. flavor : " + cream.flavor)    # 속성 접근 — 슈크림



from datetime import date, datetime

class User:                             # 클래스 정의 — 붕어빵 설계도(틀)
    def __init__(self, password:str, user_name:str, old:int, created_at = date.today(), updated_at = date.today()):   # 생성자 — 객체 생성 시 자동 실행
        # uid:고유식별번호, password: 비번, user_name:닉네임, old:나이
        # self.UID = uid/
        self.PassWord = password
        self.UserName = user_name
        self.Old = old
        self.CreatedAt = created_at
        self.UpdatedAt = updated_at

    def introduce(self):                 # 메서드 정의 — 자기소개
        print(f"저는 {self.UserName}이고 {self.Old}살 입니다!\n잘부탁드립니다!!")
    
    def CheckOld(self):
        now_date = date.today()
        if self.UpdatedAt == date.today():
            print("is already updated")
        elif self.UpdatedAt.year != now_date.year:
            self.Old += now_date.year - self.UpdatedAt.year
            self.UpdatedAt = date.today()
        elif self.UpdatedAt.year == now_date.year:
            self.UpdatedAt = date.today()

test = User("test01", "전민성", 24)
test.introduce()
test.CheckOld()
print(test.UpdatedAt.year)