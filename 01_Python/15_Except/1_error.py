# 에외처리(Exception Handling)
'''
- 예외(Exception): 
    실행 중 발생하는 오류

- 오류(Error)
    - 문법적 오류(Syntax Error): 파이썬 문법을 잘못 사용하는 경우 발생하는 오류
            키워드 잘못 입력
            if, for, def 등에서의 :을 빼거나
            블록을 위한 들여쓰기가 일정하지 않거나, 잘못 뜰여쓰거나
            문법 오류 발생 시 Vscode에서 빨간 밑줄이 그어짐
    - 실행 시간에 잘못된 메모리 접근 오류
    - 논리적 오류: 예상과 다른 결과가 나오는 경우
            알고리즘에 문제
            변수 초기화하지 않고 변경시키려 할 때
            자료형이 틀릴 때
            인덱싱/슬라이싱을 잘못 사용
    - 사용자의 잘못된 입력 오류

- 오류가 발생하면 프로그램은 중단되고 에러 메시지 출력
- 발생되는 에러의 예
    - SyntaxError   : 문법오류
    - TypeError     : 연산을 수행할 떄 연산에 맞지 않는 자료형을 사용하는 경우 발생
    - ValueError    : 값을 잘못 지정
                      문자열 포맷 서식에서 잘못된 값으로 지정한 경우
                        ex. print('%d%' % c)
    - NameError     : 변수이름이 없는 경우, 변수가 정의되지 않은 경우 사용할 때 발생
    - IndexError    : 리스트, 문자열, 튜플과 같은 시퀀스형 데이터에서 인덱스 위치를 잘못지정한 경우
    - KeyError  : 키값을 설정하지 않거나 잘못된 키값을 지정하는 경우
    - ZeroDivisionError     : 0으로 나누는 경우
    - FileNotFoundError     : 파일이나 경로가 없는 경우
    - UnboundLocalError     : 지역변수와 관련된 오류
                              += 연산을 사용하여 변수에 값을 할당할 때 초기값이 지정된 후 사용하지 않고
                              바로 사용한 경우
    - ModuleNotFoundError   : 모듈을 임포트할 때 모듈 이름을 지정하지 않거나
                              잘못된 이름으로 모듈을 지정하는 경우
    - OSError   : 파일이나 폴더의 경로를 잘못 지정해서 발생
                  백슬래시(\)를 두 번 사용하지 않고 한 번만 사용한 경우

- 파이썬의 예외(Exception)
    Exception 클래스를 상송받은 다양한 오류를 처리하기 위한 예외 클래스들이 계층적으로 구성되어 있음
    https://docs.python.org/3/library/exceptions.html#exception-hierarchy

'''

# 문법 오류(SyntaxError)
# if x > 10
#     print('hi')
#     if x > 10
#              ^
# SyntaxError: expected ':'

# TypeError
# print('나이는' + 23 + '살')
# TypeError: can only concatenate str (not "int") to str

# IndexError
# list1 = [1, 2, 3, 4]
# list1[4]
# IndexError: list index out of range

# ValueError
# print('%d%' % 90)
# ValueError: incomplete format

# UnboundLocalError
def add():
    a = a + 1

# add()
# UnboundLocalError: cannot access local variable 'a' where it is not associated with a value

# ModuleNotFoundError
# import mymodule
# ModuleNotFoundError: No module named 'mymodule'

# FileNotFoundError
with open('exception.txt', 'r') as f:
    f.read()
# FileNotFoundError: [Errno 2] No such file or directory: 'exception.txt'

# OSError
# with open('C:\workspaces\01_python\14_Module\\info.py', 'r') as f:
#     f.read()