# [함수 연습문제]
# 1-1.
# ->
# Before:10
# In Function:20
# After:10

# 1-2.
# -> [1,2,3,4,5]

# 1-3.
# -> ''

# 1-4.
# -> False

# 1-5.
# three에 들어갈 인자 없어서 오류 뜸

# 1-6.
# -> ['green', 'blue']

# 1-7.
# -> 8

# 1-8.
# -> appl

# 1-9.
# -> I Love You543210

# 1-10.
# -> ['x']

# 1-11.
# ->
# Odd
# Even

# 1-12.
# ->
# Value: 10
# Value: 20

# 1-13.
# ->
# A
# B
# C
# A
# B

# 1-14.
# ->
# A
# A
# C
# B

# 1-15.
# ->
# B
# A

# 1-16.
# ->
# A
# C
# B
# E
# D

# 1-17.
# ->
# B
# C
# B
# C
# B
# C
# A

# 1-18.
# -> print(calc_rect_area(width, height))한다면 15 출력


# 1-19.
# -> list.remove()는 반환값 없고 해당하는 첫번째 요소 제거만 함


# 2. 다음 코드 실행 시 결과값이 120일 때 빈칸에 알맞은 코드
'''
def factorial_calculator(n):
    if n in (0, 1):
        return 1
    else:
        return n * _______
print(factorial_calculator(5))
'''
# -> factorial_calculator(n - 1)

# 3. 코드에서 에러가 발생하는 이유는?
'''
hello()
def hello():
    print("Hi")

[실행 결과]
NameError: name 'hello' is not defined
'''
# -> 함수를 정의하기 전에 호출했기 때문에 에러 발생


# 4-1.
# '비트코인' 문자열을 화면에 출력하는 print_coin() 함수 정의
def print_coin():
    print('비트코인')

# 4-2.
# 1)에서 정의한 함수 호출
print_coin()

# 4-3.
# 1)에서 정의한 함수 100번 호출

for i in range(100):
    print_coin()

# 4-4.
# 4) "비트코인" 문자열을 100번 화면에 출력하는 print_coins() 함수 정의
# (조건. 한 줄에 "비트코인" 문자열을 하나씩 출력)
def print_coin():
    for i in range(100):
        print('비트코인')

# 4-5.
# 두 수를 인자로 입력 받아 곱한 후 그 결과를 반환하는 mul() 함수 정의
def mul(a, b):
    return a * b

mul2 = lambda a, b : a * b


# 4-6.
# 소문자 문자열을 인자로 받아 대문자로 변환하여 반환하는 toUpper() 함수 정의
def toUpper(str):
    return str.upper()
  
print(toUpper('hello~!'))


# 4-7.
# 리스트를 인자로 받아 짝수만 모아 반환하는 pickup_even() 함수 정의
def pickup_even(items):
    result = []
    for el in items:
        if el % 2 == 0:
            result.append(el)
    return result