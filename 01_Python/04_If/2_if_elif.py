# if-elif-else 문: 다중 if문

'''
if 조건식1:
    수행문장1
    ...
elif 조건식2:
    수행문장2
    ...
elif 조건식3:
    수행문장3
    ...
else:
    수행문장4
'''

# if ~ if ~ else: 중첩 if문
'''
    if 조건식1:
        if 조건식2:
            수행문장
        ...
    else:
        ...


    if 조건식1 and 조건식2:
        수행 문장
    else:
        ...
'''


# 문제1.
# 정수를 입력받아 양수, 음수, 0인지 출력
'''
num = int(input('숫자 입력: '))
if num > 0:
    print('양수입니다')
elif num < 0:
    print('음수입니다')
else:
    print('0입니다')
'''


# 문제2.
# 세 개의 정수를 입력받아 제일 작은 수 출력하기
# num1 = int(input('숫자1 입력: '))
# num2 = int(input('숫자2 입력: '))
# num3 = int(input('숫자3 입력: '))

# result = num1
# if result > num2:
#     result = num2
#     if result > num3:
#         result = num3
# elif result > num3:
#         result = num3
# print(result)

# 교수님 코드
'''
num1 = int(input('숫자1 입력: '))
num2 = int(input('숫자2 입력: '))
num3 = int(input('숫자3 입력: '))

if num1 < num2 and num1 < num3:
    minNum = num1
elif num2 < num3:
    minNum = num2
else:
    minNum = num3

print(f'{num1}, {num2}, {num3} 중 제일 작은 수: {minNum}')
'''


# 문제3.
# 가위바위보 게임 : 홍길동과 이몽룡 두 사람이 각각 가위, 바위, 보 중 하나를 내면 누가 이겼는지 출력하기
# hong = input('홍길동: ')
# lee = input('이몽룡: ')

# if hong == lee:
#     print('무승부')    
# elif hong == '가위':
#     if lee == '바위':
#         print('이몽룡 승')
#     else:
#         print('홍길동 승')
# elif hong == '바위':
#     if lee == '가위':
#         print('홍길동 승')
#     else:
#         print('이몽룡 승')
# else:
#     if lee == '가위':
#         print('이몽룡 승')
#     else:
#         print('홍길동 승')

# 교수님 코드
'''
hong = input('홍길동: ')
lee = input('이몽룡: ')

if hong == '가위' and lee == '보' or\
    hong == '바위' and lee == '가위' or\
    hong == '보' and lee == '바위':
    result = '홍길동이 이겼습니다'
elif hong == lee:
    result = '비겼습니다'
else:
    result = '이몽룡이 이겼습니다'

print(f'홍길동: {hong} vs 이몽룡: {lee} => {result}')
'''


# 문제4.
# 0 ~ 100점 사이의 점수를 입력하면 학점 출력
# 학점 기준
'''
    90점 이상: A
    80점 이상: B
    70점 이상: C
    60점 이상: D
    60점 미만: F
'''
score = int(input('점수를 입력하세요(0 ~ 100): '))

if score < 0 or score > 100:
    print('점수가 올바르지 않습니다')
else:
    result = 'A'
    if score < 60:
        result = 'F'
    elif score < 70:
        result = 'D'
    elif score < 80:
        result = 'C'
    elif score < 90:
        result = 'B'
    print(f'{score}점은 {result}입니다')

#교수님 코드
'''
score = int(input('점수입력(0 ~ 100): '))
if score >= 90:
    result = 'A'
elif score >= 80:
    result = B'
elif score >= 70:
    result = 'C'
elif score >= 60:
    result = 'D'
else:
    result = 'F'

print(f'{score} => {result}')    
''' 

# 참고문제.
# 문제 4에서의 학점을 사용하여 학점에 맞는 점수로 변환하기
'''
    A -> 5
    B -> 4
    C -> 3
    D -> 2
    F -> 1
    그외 문자는 오류메시지
'''
# 문자도 범위를 줄 수 있음(아스키코드 기준으로)
# 다른 언어와 다르게 기준 < 변수 < 기준 이런 식으로도 작성 가능
result = 'E'
if 'A' <= result <= 'D' or result == 'F':
    if result == 'A':
        score = 5
    elif result == 'B':
        score = 4
    elif result == 'C':
        score = 3
    elif result == 'D':
        score = 2
    else:
        score = 1
else:
    score = '오류'
print(score)


# 문제5.
# 키와 체중을 입력하여 BMI 지수를 계산하고 다음 기준에 따라 결과를 출력
# BMI 지수 계산식: 몸무게 / 키 ** 2 (키는 m단위)
'''
    저체중: 18.5 미만
    정상: 18.5 ~ 22.9
    과체중: 23 ~ 24.9
    비만: 25.0 이상
    고도비만: 30.0 이상
'''
# height = float(input('키(cm)를 입력하세요: '))
# weight = float(input('체중(kg)을 입력하세요: '))
