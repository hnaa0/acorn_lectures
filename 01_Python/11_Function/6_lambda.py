# 람다 함수(lambda function)
'''
- 익명의 함수(이름없는 함수)로 한 줄로 작성되는 함수
- 일회성으로 사용하는 작은 함수를 만들 때 편리함
- return문을 사용하지 않음
- 람다 함수의 몸체(body)는 문장이 아닌 하나의 식이다

- 람다 표현식: lambda 매개변수들 : 반환할 식
              변수명 = lambda 매개변수들 : 반환할 식
              (lambda 매개변수들 : 반환할 식)(인수들)

- 람다 함수는 함수 참조를 반환
- 변수로 람다 함수 객체를 받아서 함수 호출을 할 수 있다
'''

def add(a, b):
    return a + b

add2 = lambda a, b : a + b

def square(x):
    return x * x

print(square(10))

# 람다 함수 정의(람다 표현식)
square2 = lambda x : x * x
# 람다 함수 호출
print(square2(5))

# 람다 함수 매개변수(인수)에 기본값 설정 가능
hap = lambda x, y : x + y
print(hap(100, 30))

hap2 = lambda x, y=10 : x + y
print(hap2(100))

hap3 = lambda x=10, y=10 : x + y
print(hap3())
print(hap3(100))
print(hap3(100, 30))


# 람다 표현식을 변수에 할당하지 않고 그 자체를 호출 가능
print((lambda x=10, y=10 : x + y)())
print((lambda x=10, y=10 : x + y)(1000))
print((lambda x=10, y=10 : x + y)(20, 40))


# 람다 표현식 밖에 있는 변수 사용 가능
y = 200
print((lambda x : x + y)(1000))


# 람다 함수 사용 목적
#       : 함수의 인수 부분에서 간단하게 함수를 생성하여 사용하기 위해서
'''
    - 코드 간결화
    - 일회성 함수
    - 함수형 프로그래밍에서 사용하는 함수들과 결합: map(), filter(), sorted(), ....
    - 가독성 개선: 의미없는 함수 선언 제거
'''

def plus_10(x):
    return x + 10

print(plus_10(10))

print(list(map(plus_10, [1, 2, 3])))

print(list(map(lambda x : x + 10, [1, 2, 3])))



# 문제1.
# 정수리스트에서 짝수만 추출하여 새로운 리스트를 생성하는 함수 정의
#   - 정수리스트를 인수로 줌
#   - 일반적인 함수와 람다 함수 두 가지 방식으로 정의

num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def filter_num(items):
    result = []
    for el in items:
        if el % 2 == 0:
            result.append(el)
    return result

print('1번 일반 함수: ', filter_num(num_list))

result = list(filter((lambda a : a % 2 == 0), num_list))
print('1번 람다 함수: ', result)




# 문제2.
# 두 리스트의 동일한 인덱스에 있는 값을 합하여 새로운 리스트를 생성하고 반환하는 함수 정의
#   - 일반적인 함수와 람다 함수 두 가지 방식으로 정의

list1 = [1, 2, 3, 4]
list2 = [10, 20, 30, 40]

def list_sum(a, b):
    result = []
    short_list = min(len(a), len(b))
    for i in range(short_list):
        result.append(a[i] + b[i])
    return result

print('2번 일반 함수: ', list_sum(list1, list2))

result = list(map((lambda a, b : a + b), list1, list2))
print('2번 람다 함수: ', result)