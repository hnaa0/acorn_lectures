# 함수의 반환
'''
- 반환값(return): 함수가 특정 기능을 수행하고 돌려주는 결과값
- return 문 사용
- return문 사용하지 않은 경우 함수는 반환값이 None
- 함수의 반환값 데이터 형식은 모든 자료형 가능
    : 숫자, 논리, 문자열, 리스트, 튜플, 딕셔너리 등
- 함수의 반환값은 변수로 저장
    변수 = 함수명()
'''

def add():
    num1 = int(input('숫자1 입력: '))
    num2 = int(input('숫자2 입력: '))
    return num1 + num2

# result = add()
# print(result)

# return문이 여러 개 있으면 첫 번째 return문만 수행
# return문은 하나만 사용할 것
def multi_return():
    return 1
    return 2
    return 3

print(multi_return())

# return하는 데이터 유형1. 숫자
def return_int():
    return 10

def return_float():
    return 3.14

def return_str():
    return 'hi'

def return_bool():
    return 'hi'

def return_tuple():
    return 1, 2, 3

def return_list():
    value = [1, 2, 3] 
    return value

def return_dict():
    value = {1: 'lee', 2: 'park', 3: 'kim'}
    return value

result = return_int()
print(result)

result = return_float()
print(result)

result = return_str()
print(result)

result = return_bool()
print(result)

result = return_tuple()
print(result)

result = return_list()
print(result)

result = return_dict()
print(result)


# 문제1.
# 가로길이와 세로길이를 키보드로 입력받아 
# 면적과 둘레길이를 반환하는 함수를 정의하고 호출하기

'''
함수 이름: get_rectange()
[함수 호출 결과]
    가로 길이 입력: 10
    세로 길이 입력: 20
    사각형의 면적: 200
    사각형의 둘레: 60
'''

def get_rectange():
    width = int(input('가로 길이 입력: '))
    height = int(input('세로 길이 입력: '))

    return width * height, (width + height) * 2

x, y = get_rectange()
print(f'사각형의 면적: {x}\n사각형의 둘레: {y}')


# 문제2.
# 상품가격, 주문수량을 입력받아 주문액을 계산하여 반환하는 함수 정의 및 호출하기
'''
함수 이름: order()
[함수 호출 결과]
    상품가격 입력: 1000
    주문 수량 입력: 5
    ------------------
    상품가격: 1000원
    주문수량: 5개
    주문액: 5000원
'''

def order():
    price = int(input('상품 가격 입력: '))
    count = int(input('주문 수량 입력: '))
    cost = price * count

    return (price, count, cost)

price, count, cost = order()
print('-' * 20)
print(f'상품가격: {price}원\n주문수량: {count}개\n주문액: {cost}원')
