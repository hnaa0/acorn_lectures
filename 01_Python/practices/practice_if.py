# [조건문 연습문제]

# 1.
score = 55
if score >= 60:
    print('합격입니다')
elif score >= 40:
    print('불합격이지만 과락은 아닙니다')
else:
    print('불합격이면서 과락입니다')

# 2.
# 정수 3개를 입력받아 제일 큰 수 출력하기
num1 = int(input('정수1 입력: '))
num2 = int(input('정수2 입력: '))
num3 = int(input('정수3 입력: '))

if num1 > num2 and num1 > num3:
    max_num = num1
elif num2 > num3:
    max_num = num2
else:
    max_num = num3
print(f'제일 큰 수: {max_num}')


# 3.
# 도형을 선택해서 면적 구하기
select_num = int(input('도형 입력(1: 사각형, 2: 삼각형, 3: 원): '))

if 1 <= select_num <= 3:
    if select_num == 1:
        style = '사각형'
        a = int(input('가로 입력: '))
        b = int(input('세로 입력: '))
        result = a * b
    elif select_num == 2:
        style = '삼각형'
        a = int(input('밑변 입력: '))
        b = int(input('높이 입력: '))
        result = a * b / 2
    else:
        style = '원'
        r = int(input('반지름 입력: '))
        PI = 3.141592
        result = r * r * PI
    print(f'{style}의 면적 = {result:.2f}')
else:
    print('보기에 없는 입력값입니다')


# 4.
# 가위바위보게임
hong = input('홍길동: ')
lee = input('이몽룡: ')

if hong == lee:
    print('무승부')    
elif hong == '가위':
    if lee == '바위':
        print('이몽룡 승')
    else:
        print('홍길동 승')
elif hong == '바위':
    if lee == '가위':
        print('홍길동 승')
    else:
        print('이몽룡 승')
else:
    if lee == '가위':
        print('이몽룡 승')
    else:
        print('홍길동 승')


# 5.
# 지불 방식에 따른 할인율 계산하기
'''
[실행결과]
번호 입력 (1.현금 2.카드): 3
잘못 입력하였습니다. 종료합니다.

번호 입력 (1.현금 2.카드): 1
지불액 입력: 100000
할인율 10%
할인액: 10000원

번호 입력 (1.현금 2.카드): 2
지불액 입력: 100000
할인율 5%
할인액: 5000원
'''
type_num = int(input('번호 입력 (1.현금 2.카드): '))

if type_num != 1 and type_num != 2:
    print('잘못 입력하였습니다. 종료합니다.')
else:
    price = int(input('지불액 입력: '))
    if type_num == 1:
        discount = price * 0.1
        print('할인율 10%')
    else:
        discount = price * 0.05
        print('할인율 5%')

    print(f'할인액: {discount:.0f}원')


# 6.
# 16진수 글자 하나를 입력하면 16진수인지 아닌지를 구분하며 
# 16진수인 경우 10진수로 변환하여 출력하는 프로그램 작성
'''
[실행결과]
16진수 한 글자 입력: a
10진수 ===> 10

16진수 한 글자 입력: F
10진수 ===> 15

16진수 한 글자 입력: G
16진수가 아닙니다
'''
input_value = input('16진수 한 글자 입력: ')

if 'a' <= input_value <= 'f' or 'A' <= input_value <= 'F' or 0 <= int(input_value) <= 9:
    print(f'10진수 ==> {int(input_value, 16)}')
else:
    print(f'16진수가 아닙니다.')


# 교수님코드
# 방법1.
if len(input_value) == 1:
    if input_value in '0123456789abcdefABCDEF':
        decimal = int(input_value, 16)
        print(f'10진수 ==> {decimal}')
    else:
        print(f'16진수가 아닙니다.')

# 방법2.
if len(input_value) == 1:
    if input_value.isalpha():   
        input_value = input_value.lower()
    if input_value in '0123456789abcdef':
        decimal = int(input_value, 16)
        print(f'10진수 ==> {decimal}')
    else:
        print(f'16진수가 아닙니다.')