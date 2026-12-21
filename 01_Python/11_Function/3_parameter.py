# 함수의 입력값: 매개변수(parameter)
'''
    - 매개변수(parameter): 함수에 전달되는 갑슬 받는(저장) 변수
                    함수 정의 시 사용되는 입력값
    - 인수(argument): 함수에 실제로 전달되는 값
                    함수 호출 시 사용되는 입력값
    
    - 매개변수의 자료형: 파이썬의 자료형 모두 사용 가능
    - 매개변수의 수는 0개 이상 사용
    - 매개변수의 길이가 가변적인 경우 *매개변수명 사용 => 가변길이 매개변수
    - 매개변수의 순서: 함수 정의 시 순서와 실인수 입력 순서가 동일
        => 위치 인수(position arguments)
            - 함수 호출 시 위치에 의해 구별하는 방식
            - 매개변수의 순서대로 인수를 전달
    - 매개변수의 기본값을 설정할 수 있음 => 디폴트 매개변수

    - 키워드 인수(keyword argument): 매개변수이름 = 값
        - 인수들 앞에 키워드(매개변수)를 두어서 인수를 구별
        - 인수의 위치가 매개변수의 위치와 달라도 됨
'''

def add(a, b):    # a, b: parameter
    print(f'{a}+{b}={a+b}')

add(10, 30)    # 10, 30: argument


# 문제1.
# 세 개의 값의 평균을 반환하는 함수
def get_average(x, y, z):
    '''
        x, y, z: 입력 매개변수
    '''
    return (x+y+z)/3

kor = 100
eng = 80
math = 85
value = get_average(kor, eng, math)    # kor, eng, math: 인수
value = get_average(100, 80, 85)    # 인수를 리터럴로 입력
print(f'평균={value}')


# 문제2.
# 두 값의 합을 구하는 함수
def add1(a, b):
    return a + b


# 문제3.
# 세 값의 합을 구하는 함수
def add2(a, b, c):
    return a + b + c


# 문제4.
# 네 개 값의 합을 구하는 함수
def add3(a, b, c, d):
    return a + b + c + d


# 가변길이 매개변수
#   - 입력 매개변수의 길이가 가변적인 경우 *를 사용
#   - 사용형식: *args, **kwargs
#   - 가변길이 매개변수 => *args: 튜플 형식, **kwargs: 딕셔너리 형식
def add(*a):
    print('a => ', a, type(a))
    if len(a) > 0:
        total = 0
        for i in a:
            total += i
        return total
    else:
        return '값을 입력해주세요!'

print('가변길이 매개변수: *args')
print(add1(1, 3))
print(add2(1, 3, 2))
print(add3(1, 3, 2, 4))
print(add(1, 3))
print(add(1, 3, 2, 5))
print(add())


def info(**kwargs):
    print(kwargs, type(kwargs))
    for k, v in kwargs.items():
        print(k, v)

print('가변길이 매개변수: **kwargs')
info(id='123', name='hong')
info(id='456', name='kang', age=20)
print('-'*20)
print()

# 디폴트(default) 매개변수
'''
    - 매개변수의 기본값 설정
'''

def greeting(name, msg='hello'):
    print(f'{name}, {msg}!')

greeting('hong', 'hihi')
greeting('hong', '반가워')
greeting('hong', 'ㅎㅇㅎㅇ')
greeting('hong')

# 디폴트 매개변수는 기본값이 없는 매개변수 앞에 올 수 없음
# 디폴트 매개변수는 뒤에 있어야 함
# def greeting2(msg='hello', name):
#     print(f'{name}, {msg}!')
# SyntaxError: parameter without a default follows parameter with a default

def show_info(name, year=4, age=23):
    print(f'이름:{name}, 학년:{year}, 나이:{age}')

show_info('nana')
show_info('mimi', 1)
show_info('momo', 3, 30)

# 키워드 인수(keyword argument): 매개변수이름 = 값
show_info('fizz', year=2, age=10)


def sub(a, b):
    return a - b

# 위치 인수
print(sub(10, 5))    # 10 -> a, 5 -> b

# 키워드 인수: 인수의 위치가 달라도 됨
print(sub(b=10, a=5))    # 10 -> b, 5 -> a
print(sub(a=100, b=5))    # 100 -> a, 5 -> b

# 위치 인수와 키워드 인수를 앞에 사용할 수 있으나,
# 위치 인수를 키워드 인수보다 앞에 두어야 함(디폴트 매개변수)
# print(sub(b=10, 5))
# # SyntaxError: positional argument follow keyword argument
print(sub(5, b=10))
