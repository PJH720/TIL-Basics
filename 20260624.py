# %%
name = "smith"  # 길이
print(len(name))
# offset(indexing)
print(name[2])  # i

# %%
print(name[1:3])
print(name)

# %%
for ch in name:
    print(ch)
print(name[::-1])

# %%
name = "Tom"
print(f"이름은 {name}이다")
# %%
s = "python"
print(dir(s))
# %%
print(s.upper())
print(s)
# %%
year = 2026
month = 6
day = 22
date = year + "-" + month + "-" + day  # TypeError: unsupported operand type(s)
# %%
year = 2026
month = 6
day = 22

date = str(year) + "-" + str(month) + "-" + str(day)

print(date)

# %%
a = "123"
b = "10"

print(a + b)  # 12310

result = int(a) + int(b)

print(result)

# %%
s = "python"
print(s[0])
s[0] = "C"  # error
# %%
nums = [1, 2, 3]
nums[0] = 100
print(nums)
# %%
print("python")
print("python")

# 여려줄 문자열

text = """
안녕하세요
파이썬입니다
"""
print(text)

text = """
안녕하세요
파이썬입니다
"""
print(text)

# 이스케이프 문자
print("Hello\nPython")

# Raw 문자열 : 문자열 안의 이스케이프 문자(\n, \t, \\ 등)를 특별하게 해석하지 않고 그대로 표현
print(r"C:\Users\data")

# f-string : 문자열 안에 변수 표현식{변수} 사용
name = "Tom"
print(f"이름은 {name}이다")
# %%
year = 2026
month = 6
day = 22

date = str(year) + "-" + str(month) + "-" + str(day)

print(date)
# %%
a = "123"
b = "10"

print(a + b)  # 12310

result = int(a) + int(b)

print(result)

# %%
s = "python".upper()
print(s)
s2 = s.lower()
print(s2)
# %%
s = "python"
print(dir(s))
# %%
text = "Python Programming"

print(text.upper())  # 모두 대문자
print(text.lower())  # 모두 소문자
print(text.capitalize())  # 첫 글자만 대문자
print(text.title())  # 각 단어 첫 글자 대문자

# %%
text = "   Python   "

print(text.strip())  # 양쪽 공백 제거
print(text.lstrip())  # 왼쪽 공백 제거
print(text.rstrip())  # 오른쪽 공백 제거


# %%

text = "Python Programming"

print(text.find("Pro"))
print(text.find("Java"))
print(text.startswith("Python"))
print(text.endswith("ing"))
# %%
text = "I like Java"

print(text.replace("Java", "Python"))

# %%
data = "apple,banana,orange"

result = data.split(",")

print(result)  # ['apple', 'banana', 'orange']
# %%
fruits = ["apple", "banana", "orange"]

result = ", ".join(fruits)

print(result)
# %%
text = "banana"

print(text.count("a"))  # 3
print(text.count("na"))  # 2
# %%
print("123".isdigit())  # 문자열이 숫자로만 구성되어 있는가?
print("Python".isalpha())  # 문자열이 영문자(또는 한글 등 문자)로만 구성되어 있는가?
print("Python123".isalnum())  # 문자열이 문자와 숫자로만 구성되어 있는가?
# %%
num = "100"

print(num.zfill(5))  # 전체 길이가 5가 되도록 왼쪽을 0으로 채움
print(num.center(10))  # 전체 길이가 10이 되도록 가운데 정렬
print(num.ljust(10))  # 전체 길이가 10이 되도록 왼쪽 정렬
print(num.rjust(10))  # 전체 길이가 10이 되도록 오른쪽 정렬

# 00100
#   100
# 100
#       100
# - 전화번호 연결

# %%
phone1 = "010"
phone2 = "1234"
phone3 = "5678"

phone = "-".join([phone1, phone2, phone3])

print(phone)

# %%
phone1 = "010"
phone2 = "1234"
phone3 = "5678"

phone = "-".join([phone1, phone2, phone3])

print(phone)
# %%
email = "python@test.com"

user_id = email.split("@")[0]  #  # @를 기준으로 분리한 후 첫 번째 요소(인덱스 0) 추출

print(user_id)
# %%
filename = "report.xlsx"

ext = filename.split(".")[-1]  # # .을 기준으로 분리한 후 마지막 요소(인덱스 -1) 추출

print(ext)

# %%
# 1) 문자 채우기, 정렬
name = "Python"

print(f"{name:*<15}")  # 왼쪽 정렬, 빈칸은 *로 채움
print(f"{name:*^15}")  # 가운데 정렬, 빈칸은 *로 채움
print(f"{name:*>15}")  # 오른쪽 정렬, 빈칸은 *로 채움
# %% # 변수 사용 가능
w = 15
print(f"{name:*>{w}}")  # 오른쪽 정렬, 빈칸은 *로 채움


# %% # 2) 숫자 채우기
num = 123

print(f"{num:08}")  # 전체 8자리 문자로 변경 후, 부족한 자리는 0으로 채움
print(f"{num:010}")

# %% # 3) 부호 포함 출력
a = 150
b = -50

print(f"{a:+}")  # 문자열 변경시 양수는 +, 음수는 - 표시
print(f"{b:+}")  # 음수는 - 표시

# %% # 4) 양수는 공백, 음수만 부호 포함 출력
c = 100
d = -100

print(f"{c: }")  # 양수 앞에 공백
print(f"{d: }")  # 음수는 - 유지

# %% # 5) 천 단위 구분기호 출력
sales = 1234567890
print(f"{sales:,}")  # 천 단위마다 콤마 추가

# %% # 6) 천 단휘 구분기호 + 자릿수 맞춤
sales2 = 1234567
print(f"{sales2:>15,}")  # 오른쪽 정렬 + 천 단위 구분
print(f"{sales2:<15,}")  # 오른쪽 정렬 + 천 단위 구분

# %% # 7) 소수점 반올림
pi = 3.1415926535
print(f"{pi:.2f}")  # 소수점 둘째 자리까지 반올림 후 문자열 출력
print(f"{pi:.4f}")  # 소수점 넷째 자리까지

# %% # 8) 지수 표기법
num = 123456789
print(f"{num:e}")  # 소문자 e
# 1.234568e+08
print(f"{num:E}")  # 대문자 E
# 1.234568E+08

# %% # 9) 백분율 표시
rate = 0.8746
print(f"{rate:.0%}")  # 100을 곱하고 반올림
print(f"{rate:.1%}")  # 100을 곱하고 소수점 첫째 자리까지 반올림 % 표시
print(f"{rate:.2%}")

# 87%
# 87.5%
# 87.46%

# %% # 10) 2진수, 8진수, 16진수
num = 255
print(f"{num:b}")  # 11111111 2진수
print(f"{num:o}")  # 377      8진수
print(f"{num:x}")  # ff       16진수 소문자
print(f"{num:X}")  # FF       16진수 대문자

# %% # 11) 날짜 포맷팅
# 파이썬 언어에 포함된 객체/함수라도 내장객체/함수와 모듈안에 포함된 객체/함수로 구분된다.
# 모듈안에 포함된 것들은 import가 필요하다. 뒤에서 모듈수업때 설명
from datetime import (
    datetime,  # datetime 모듈(module) 안에 있는 datetime 클래스(객체)를 가져온다.
)

today = datetime.now()
print(f"{today:%Y-%m-%d}")  # 연-월-일
print(f"{today:%H:%M:%S}")  # 시:분:초
print(f"{today:%Y/%m/%d %H:%M}")  # 날짜 + 시간
# 2026-06-22
# 19:48:14
# 2026/06/22 19:48

# %% # 12) 변수와 값을 같이 출력
name = "Kim"
age = 20
print(f"{name=}")  # 변수명=값
print(f"{age=}")

# %% # 13) 계산결과
a = 10
b = 20
print(f"{a} + {b} = {a + b}")  # 계산식 결과 출력
print(f"{a*b=}")  # 변수명 포함 출력

# %% # 14) 표형태로 출력
name = "홍길동"
age = 25
score = 95.5

print(f"{'이름':<10}{'나이':<10}{'점수':<10}")
print(f"{name:<10}{age:<10}{score:<10.1f}")

# %% # 15) 복합
money = 3500000.75
print(f"{money:>15,.2f}")
# > : 오른쪽 정렬
# 15 : 전체 폭 15칸
# , : 천 단위 콤마
# .2f : 소수점 2자리 실수

# %% # 16) 보고서 형태
income = 123456789
expense = 98765432
profit = income - expense

print(f"{'매출':<10}: {income:>15,}")
print(f"{'비용':<10}: {expense:>15,}")
print(f"{'이익':<10}: {profit:>15,}")
# %%
name = "Park"
age = 30

# f-string 기본 사용
print(f"이름: {name}, 나이: {age}")  # 변수 값을 문자열 안에 직접 삽입

# 소수점 자리수 지정
pi = 3.141592
print(f"{pi:.2f}")  # 소수점 둘째 자리까지 출력 → 3.14

# 자리수(폭) 지정
num = 7
print(f"{num:5}")  # 전체 5칸 확보, 오른쪽 정렬 → '    7'
print(f"{num:05}")  # 빈칸을 0으로 채움 → 00007

# %%
# 기본 사용
print("이름: {}, 나이: {}".format("Park", 30))  # {} 순서대로 값 들어감

# 인덱스 사용
print("이름: {0}, 나이: {1}".format("Park", 30))  # 번호로 위치 지정

# 이름 지정
print("이름: {name}, 나이: {age}".format(name="Park", age=30))
# 변수 이름으로 직접 지정 가능


# %%
