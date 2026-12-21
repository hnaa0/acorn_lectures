# 지역변수와 전역변수
'''
[지역변수(local variable)]
- 함수 내부에서 정의된 변수: 매개변수도 지역변수
- 함수 안에서만 사용 가능
- 함수 호출 시 생성되고 함수가 종료되면 소멸되어 사용 불가
'''

def show():
    a = 1    # a: 지역변수
    print(a)

a = 100    # a: 전역변수
show()
print(a)

def show2(a):
    a = a + 1
    print(a)

show2(10)
print(a)

'''
[전역변수(global variable)]
- 함수 외부에서 정의된 변수
- 프로그램 내 모든 곳에서 사용 가능
- 함수 내에서 전역변수 값을 변경 가능
- 동일한 이름의 변수가 함수 외부와 내부에 존재할 때 서로 다른 변수로 인식 (원칙)
- 함수 내부에서 전역변수 값을 변경 가능: global 키워드 사용
'''

a = 1

def show3():
    c = a + b    # a, b: 전역변수, c: 지역변수
    print(a, b, c)

b = 2
show3()
print(a, b)

def add2():
    a = a + 1    # a: 전역변수, 전역변수를 변경하려면 오류 발생(UnboundLocalError)
    c = a + b
    print(a, b, c)

# add2()
# UnboundLocalError: cannot access local variable 'a' where it is not associated with a value

# 전역변수를 함수 내부에서 변경하려면 global 키워드 사용
# 동일한 이름의 지역변수와 전역변수가 있을 때 지역변수 우선순위가 전역변수보다 높음


def add2():
    global a
    a = a + 1
    c = a + b
    print(a, b, c)

add2()

def sub(x, y):
    global a

    a = 7
    x, y = y, x    # x, y 교환
    b = 3
    print('함수내부')
    print(a, b, x, y)

a, b, x, y = 1, 2, 3, 4
sub(x, y)
print('함수외부')
print(a, b, x, y)


# 리스트를 함수에 전달할 경우:
#       - 전달된 리스트는 내부변수이지만 mutable한 데이터이므로 함수 내부에서 변경하면 변경 내역이 반영됨
#       - 전달된 리스트는 함수 내부에서만 독립적으로 사용하고 외부의 리스트를 변경하지 않으려면
#         copy() 메서드를 사용하여 깊은 복사를 한 뒤 사용해야 함

def show_list(my_list):    # my_list: 지역변수
    print(f'함수내부 my_list: {my_list}, id={id(my_list)}')
    my_list[-1] = 100000

def show_list2(my_list):    # my_list: 지역변수
    new_list = my_list.copy()
    print(f'함수내부 my_list: {new_list}, id={id(new_list)}')
    new_list[-1] = 100
    print(new_list)

my_list = [1, 2, 3, 4]    # 전역변수
show_list(my_list)
print(f'함수외부 my_list: {my_list}, id={id(my_list)}')
show_list2(my_list)
print(f'함수외부 my_list: {my_list}, id={id(my_list)}')


# 딕셔너리를 함수에 전달할 경우
#       - 리스트를 전달하는 경우와 동일
#       - 함수 인자로 전달된 딕셔너리는 함수 내부에서 변경시 원본을 변경하는 것이 됨
#       - 함수 내부에서 원본을 변경하지 않고 전달받은 딕셔너리를 사용하려면 copy() 메서드로 복사 한 후 사용

def show_dict(info):
    print('함수내부: ', info, id(info))
    info['연락처'] = '010-111-1111'

info = {'이름': 'hong', '나이': 30}
show_dict(info)
print('함수외부: ', info, id(info))


# global, nonlocal
# - 함수 외부, 내부 또는 중첩함수에서 사용되는 동일한 이름의 변수들에 대한 사용 범위 구분


# nonlocal 키워드
'''
    - 함수 내부에서 선언된 내부 함수(inner function)의 변수 사용 범위를 local에서 nonlocal로 지정
    - 중첩 함수 내에서 비지역 변수를 대상으로 시용
'''


# 중첩함수(내부함수)
'''
def func():
    a = 10
    def inner_func():
        a = 20
        print('inner_func(): ', a)
    inner_func()
    print('func(): ', a)
'''
'''
def func():
    global a
    a = 10
    def inner_func():
        a = 20
        print('inner_func(): ', a)
    inner_func()
    print('func(): ', a)
'''
def func():
    a = 10
    def inner_func():
        nonlocal a
        a = 20
        print('inner_func(): ', a)
    inner_func()
    print('func(): ', a)

a = 100
func()
print('전역변수: ', a)