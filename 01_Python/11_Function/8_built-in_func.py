# 내장함수(built-in function)
'''
- 파이썬이 미리 만들어 내장되어 있는 함수
- import문을 사용하지 않고 사용하는 함수
- 문서: https://docs.python.org/ko/3/library/functions.html
'''

# 수치계산 관련 내장함수들
# abs(): 절대값 반환
print(abs(-10))

# min(), max(), sum()
print(min([1, 5, -10]))
print(max([1, 5, -10]))
print(sum([1, 5, -10]))

# pow(x, y), divmod(x, y)
print(pow(10, 3))    #  x의 y승
print(divmod(10, 3))    # x를 y로 나눈 몫과 나머지를 튜플로 반환

# round(): 실수를 반올림, int(): 소수점 제거(버림)
# 참고. math 모듈의 floor(), ceil() 함수
#      floor(): 내림, ceil(): 올림
print(round(3.1415, 3))
print(int(3.1415))

import math
print(math.ceil(3.14159))
print(math.floor(3.14159))

from math import ceil, floor
print(ceil(3.14159))
print(floor(3.14159))

# 문자코드 관련 함수: chr(), ord(), ascii()
'''
chr(정수): 유니코드의 값을 문자로 반환
ord(문자): 문자를 유니코드 값으로 변환
ascii(객체): 객체를 ASCII 문자열로 표현
'''

print(chr(48))
print(chr(97))
print(chr(8361))
print(chr(44032))
print(chr(44039))

print(ord('A'))
print(ord('가'))

print(ascii('phthon'))
print(ascii('가나다'))
print(ascii(['가', '\uac00']))

# 논리값 관련 함수: any(), all()
'''
any(): 하나라도 True이면 True
all(): 모두 True인 경우만 True
'''

print(any([True, False, False])) # True
print(all([True, False, False])) # False
print(all([True, True, True])) # True

print(any([0, 0, 5])) # True
print(all([0, 0, 5])) # False
print(all([1, 2, 5])) # True
print(all([-1, 2, 5])) # True

# 정수 진법 변환: bin(), oct(), hex()
# 문자열을 숫자로 변환: int(), float()
# 숫자를 문자열로 변환: str()
# 논리형으로 변환: bool()
# 데이터 유형 반환: type()
# 객체의 주소값(레퍼런스) 반환: id()
# 출력/입력: print(), input()
# 자료구조 생성/변환: list(), tuple(), dict(), set()
# 표현식 그대로 연산 수행/실행: eval()

print(eval('10'))
print(eval('10.5'))
print(eval('10.5 + 5'))

# 지정하는 범위값을 반복 가능한 객체로 반환: range(start, stop, step)
# 요소의 길이 반환: len()
# 객체 메모리 제거: del()
# 요소 정렬: sorted()
# 요소 역순으로: reversed()

# map(function, iterable): iterable한 각 요소가 함수 function에 의해 수행된 결과 반환
def plus10(x):
    return x + 10

print(list(map(plus10, [1, 2, 3, 4])))
print(tuple(map(plus10, [1, 2, 3, 4])))
print(tuple(map(lambda x : x + 10, [1, 2, 3, 4])))

# filter(function, iterable): 
#   반복 가능한 자료형의 요소들이 함수(function)에 입력되었을 때 True인 결과만 묶어서 반환
def positive(x):
    return x > 0

print(list(filter(positive, [-10, 3, 4, 0, -7, 5])))
print(list(filter(lambda x : x % 2 == 0, [-10, 3, 4, 0, -7, 5])))

# zip(*iterable): 각 iterable에서 동일한 인덱스의 요소를 추출하여 묶어서 반환
print(list(zip([1, 2, 3], ['one', 'two', 'three'])))
print(list(zip([1, 2, 3, 4], ['one', 'two', 'three'])))
# print(list(zip([1, 2, 3, 4], ['one', 'two', 'three'], strict=True))) strict=True 시 개수가 안맞으면 오류
print(list(zip(['피자', '치킨', '떡볶이'], ['김치', '피클', '단무지'])))

# enumerate(sequence): 인덱스 값을 포함하는 enumerate 객체 반환
print(list(enumerate(['피자', '치킨', '떡볶이'])))

help(enumerate)