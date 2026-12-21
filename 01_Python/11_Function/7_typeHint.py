# 타입 힌트(type hint)
'''
    - 변수, 함수의 매개변수, 반환값의 자료형을 코드에 명시하는 방법
    - 파이썬은 동적타이핑 언어이므로 타입을 반드시 지정할 필요가 없으나
    규모가 커질수록 작업을 원활하게 수행하기 위해 타입힌트 사용을 권장
        - 코드 이해
        - 자동 완성
        - 오류 발견
        - 협업
    - 사용 이유
        - 가독성 향상
        - 버그 감소
        - 협업 용이
    - 타입힌트가 강제적이지는 않음

    - 기본 타입힌트: 파이썬 자료형
        정수: int
        실수: float
        문자열: str
        논리형: bool
        리스트: list
        튜플: tuple
        딕셔너리: dict
        세트(집합): set
    
    - 반환형은 자료형, 반환이 없는 경우 None
'''

'''
[타입힌트 적용 사례]
# bin() 함수 정의
def bin(number: SupportsIndex,) -> str

Return the binary representation of an integer.

>>> bin(2796202)
'0b1010101010101010101010'



# input() 함수 정의
def input(prompt: object = "",) -> str

Read a string from standard input. The trailing newline is stripped.
The prompt string, if given, is printed to standard output without a trailing newline before reading input.
If the user hits EOF (*nix: Ctrl-D, Windows: Ctrl-Z+Return), raise EOFError. On *nix systems, readline is used if available.
'''

def add(a : int, b : int) -> int:
    return a + b

print(add(10, 3))
print(add(3.5, 10))
print(add('a', 'b'))
print(add([1, 2], [3, 4]))


# 기본타입 힌트
def hello(name: str) -> None:
    print(name)

def square(x: float) -> float:
    return x * x


# 문제1. 
# 정수에 대해 짝수인지 판별하는 함수
def is_even(x : int) -> bool:
    return x % 2 == 0


# 여러 개의 매개변수
def calc(price: int, count: int, discount: float) -> float:
    return price * count * (1 - discount)


# 리스트 타입힌트
# 문제1.
# 정수 리스트의 요소들을 모두 더한 결과를 반환하는 함수
def avg_list(scores: list) -> int:
    return sum(scores)

print(avg_list([1, 2, 3]))

'''
def avg_list(scores : list[int]) -> float:
    total = 0
    for score in scores:
        total = total + score
    return total / len(scores)


'''

# 문제2.
# 이름 리스트를 하나의 문자열로 변환하는 함수
def join_names(names: list) -> str:
    result = ''
    for name in names:
        result += name
    return result

print(join_names(['mimi', 'nana']))

'''
def join_names(names: list[str]) -> str:
    return ','.join(names)
'''


# 튜플 타입힌트
def get_pos() -> tuple[int, int]:
    return 10, 20

def student() -> tuple[str, int]:
    return ('lee', 20)


# 딕셔너리 타입힌트
def get_score() -> dict[str, int]:
    return {'lee': 100, 'choi': 90}


# 세트 타입힌트
def get_unique() -> set[str]:
    return {'a', 'c', 'z'}


# typing 모듈을 이용한 타입힌트
'''
    Any: 어떤 자료형도 허용
    Union: 여러 타입 허용
    Optional: 값이 없을 수도 있음
    Callable: 함수를 매개변수로 전달
'''
from typing import Any, Union, Optional, Callable

def show(data: Any) -> None:
    print(data)

show(10)
show(10.5)
show('jhi')
show([1, 2])
show({'lee': 80})

# 여러 데이터 유형 허용
def square(x: int | float):
    return x * x

def square(x: Union[int, float]):
    return x * x

def print_name(name: str | None):
    print(name)

def print_name(name: Optional[str]):
    print(name)

def hello(name: str='guest'):
    print(name)

def test(data:list[int]) -> dict[str,int]:
    pass

def test(data:list[dict[str,int]]):
    pass

def add(x:int, y:int):
    return x + y

def calc(func: Callable[[int, int], int],
         a: int, b: int):
    return func(a, b)

print(calc(add, 3, 5))


# docstring: 함수의 매개변수와 반환값에 대한 설명문
#   - 코드의 가독성, 유지보수성, 협업 효율성 높일 수 있음
#   - 타입힌트와 같이 사용할 것을 권장

def avg_list(scores : list[int]) -> float:
    '''
    학생 점수 평균계산
    Args:
        scores: 학생 점수 리스트
    Returns:
        평균 점수
    '''
    return sum(scores) / len(scores)


# 문제.
# 두 정수 또는 실수를 입력받아 곱한 결과를 반환하는 함수
# : 타입힌트와 docstring을 지정
def  multi(x:int | float, y:int | float) -> float:
    '''
    두 수의 곱
    Args:
        x: 정수 또는 실수1
        y: 정수 또는 실수2
    Returns:
        곱한 결과
    '''
    return x * y

print(multi(5, 4))

# 문제.
# 정수형 리스트 요소 중 가장 큰 값을 반환하는 함수
# : 타입힌트와 docstring을 지정
def find_max(x: list[int]) -> int:
    '''
    정수 리스트 중 가장 큰 값 반환
    Args:
        x: 정수 리스트
    Returns:
        가장 큰 값
    '''
    return max(x)

print(find_max([5,60,88,55,965,1]))


# 문제.
# 학생들의 이름과 점수를 저장하는 딕셔너리를 입력받아 평균 점수를 반환하는 함수
student_scores = {'kim': 96, 'lee': 100, 'choi': 80}

def score_avg(data: dict[str,float]) -> float:
    '''
    학생들의 평균점수 반환
    Args:
        data: '학생이름(str): 점수(float)'로 구성된 딕셔너리
    Returns:
        평균 점수
    '''
    total = 0
    scores = data.values()
    for score in scores:
        total += score
    return total / len(scores)

print(score_avg(student_scores))

# 문제.
# 함수를 매개변수로 전달받아 실행하는 함수를 정의하고
# 앞에서 작성한 두 수의 덧셈 함수 add(), 곱셈 함수 multi()를 적용하여 실행해보기
def calc(func:Callable[[Union[int, float], Union[int, float]], Union[int, float]], 
         a: int, b: int):
    '''
    연산 함수를 불러와서 연산 수행
    Args:
        func: 연산 함수
        a: 연산 함수의 인자로 사용할 정수 또는 실수1
        b: 연산 함수의 인자로 사용할 정수 또는 실수2
    Returns:
        계산 값
    '''
    return func(a, b)

print(calc(add, 5, 3))
print(calc(multi, 5, 3))