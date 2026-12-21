'''
- 예외 처리
    - 오류 발생 시 프로그램을 중단하지 않고
      오류(예외)가 발생할 지점에 예외를 피하거나 다른 수행을 함으로써 정상 실행이 되도록 하는 방식

    try:
        예외 발생 가능 문장
    except:           
        예외 처리
    else:
        예외가 발생하지 않는 경우 수행문장       
    finally:
        예외발생유무와 상관없이 항상 실행되는 문장
    
    else ~ finally 생략가능
'''

a = int(input('숫자1: '))
b = int(input('숫자2: '))

try:
    result = a / b
except:
    print('오류 발생')
else:
    print(f'{a}/{b}={result}')


# 최상위 Exception 지정하여 처리
# 에러메시지 변수를 사용하여 에러 내용 출력
#   : 에러종류 as 에러메시지 변수
try:
    result = a / b
except Exception as e:
    print('오류 발생', e)
else:
    print(f'{a}/{b}={result}')


# 에러 종류를 명시하여 처리
try:
    num = int(input('숫자입력: '))
except ValueError as e:
    print('숫자가 아닙니다.', e)
else:
    print(num)


# 여러 개의 예외 처리문 사용하는 경우
#   : 예외발생 가능한 문장이 여러 개 있는 경우 첫 번째 예외상황을 만나면 이를 처리하고 프로그램을 정상종료하므로
#     뒤의 예외는 처리하지 못함(첫 번째 에러만 처리됨)
'''
a = [1, 2, 3]
try:
    print(a[len(a)])
    print(10/0)
except ZeroDivisionError as e:
    print('0으로 나눌 수 없습니다', e)
except IndexError as e:
    print('인덱스 범위를 벗어났습니다.', e)
'''

# 오류 발생 시 아무것도 하지 않고 넘어가기
try:
    f = open('C:/workspaces/01_Python/15_Except/error.py', 'r', encoding='utf-8')
except:
    pass
else:
    data = f.read(100)
    print(data)
    f.close()


# 예외 발생 여부와 상관없이 항상 수행되는 블록 finally()
try:
    f = open('C:/workspaces/01_Python/15_Except/1_error.py', 'r', encoding='utf-8')
except:
    pass
else:
    data = f.read(100)
    print(data)
    f.close()
finally:
    print('종료')