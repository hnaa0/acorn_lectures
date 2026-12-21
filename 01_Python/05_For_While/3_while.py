# while문: 조건이 만족할 때까지 반복
'''
    초기값
    while (조건식):
        반복문장들
        반복을 중지할 문장(조건이 False가 되도록) => 증감
  
    # 무한루프
    초기값
    while True(or 1):
        반복문장들
        반복을 중지할 문장(조건이 False가 되도록) => => 증감
'''
'''
    # for문
    for 변수 in range(시작값, 끝값+1, 증가값):
        반복문장
    
    # while문
    변수 = 시작값   # 초기화
    while 변수 < 끝값+1 (or <= 끝값):
        반복문장
        변수 = 변수 + 증가값 (변화량)
'''


# 문제1.
# 1에서 10사이의 정수들의 합
# total = 0
# for i in range(1, 11):
#     total += i


# total = 0
# i = 1
# while i < 11:
#     total += i
#     i += 1
# print(f'i = {i}, total = {total}')
    

# 문제2.
# 구하고 싶은 배수를 지정하고, 1부터 100까지의 정수 중 입력한 배수들의 합 구하기
'''
[실행결과]
배수는?
1부터 100까지의 모든 _의 배수의 합은 ---입니다.
'''

# num = int(input(f'배수는? '))

# # for문
# sum = 0
# for i in range(1, 101):
#     if i % num == 0:
#         sum += i
# print(f'for문 => 1부터 100까지의 모든 {num}의 배수의 합은 {sum}입니다.')

# # while문
# sum = 0
# i = 1
# while i < 101:
#     if i % num == 0:
#         sum += i
#     i += 1
# print(f'while문 => 1부터 100까지의 모든 {num}의 배수의 합은 {sum}입니다.')


# 문제3.
# 한 자리 숫자를 계속 입력하여 입력한 숫자를 출력하되, 7을 입력하면 종료하기

# [방법1]
status = True
while status:
    num = int(input('한 자리 숫자를 입력하세요: '))
    print(f'숫자: {num}')

    if num == 7:
        print('입력을 종료합니다.')
        status = False

# [방법2]
value = 0
while value != 7:
    value = int(input('한 자리 숫자를 입력하세요: '))
    print(f'숫자: {value}')

# [방법3]
n = int(input('한 자리 숫자를 입력하세요: '))
while n != 7:
    print(f'숫자: {n}')
    n = int(input('한 자리 숫자를 입력하세요: '))

# [방법4]
while 1:
    x = int(input('한 자리 숫자를 입력하세요: '))
    print(f'숫자: {x}')

    if x == 7:
        break