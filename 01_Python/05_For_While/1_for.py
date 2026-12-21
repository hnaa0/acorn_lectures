# 반복문(loop): 조건이 만족하는 경우 반복적으로 문장(들)을 수행
'''
for문: 반복 횟수가 정해진 경우
while문: 조건이 만족하는 경우 반복
'''

# for문 형식
'''
    for 변수 in 대상:
        반복문장들 (변수를 사용)
'''

# # 1 ~ 10 사이의 정수 출력하기
# for i in [1,2,3,4,5,6,7,8,9,10]:
#     print(i, end=' ')

# print()

# # range() 함수
# '''
#     range(stop): 0에서 stop - 1까지 1씩 커지는 정수
#     range(start, stop): start에서 stop - 1까지 1씩 커지는 정수
#     range(start, stop, step): start에서 stop - 1까지 step씩 커지는 정수
# '''
# for i in range(1, 10):
#     print(i, end=' ')

# print()

# for i in range(10):
#     print(i, end=' ')

# print()

# for i in range(1, 10, 2):
#     print(i, end=' ')

# print()

# result = ''
# for fruit in ['apple', 'banana', 'mango']:
#     result += fruit + ' '
# print(result)

# # 반복을 나타내는 변수를 사용하지 않는 경우 변수이름 대신 _ 사용
# for _ in range(0, 10, 3):
#     print('반가워요')


# 문제1.
# 1 ~ 100까지의 합 계산하여 출력하기
sum = 0
for i in range(100):
    sum += i + 1
print(f'1부터 100까지의 합은 {sum}')

# 교수님 코드
'''
total = 0
for num in range(1, 101):
    total = total + num
print('1부터 100까지의 합은 %d' %total)
'''


# 문제2.
# 두 정수 사이(두 정수 포함)의 숫자들의 합계 계산하고 출력하기
# 두 정수는 입력받음
'''
[실행결과]
숫자1 입력: 3
숫자2 입력: 30
3부터 30까지의 합: 
'''
num1 = int(input('숫자1 입력: '))
num2 = int(input('숫자2 입력: '))

sum = 0
for i in range(num1, num2 + 1):
    sum += i
print(f'{num1}부터 {num2}까지의 합: {sum}')

# 교수님 코드
'''
num1 = int(input('숫자1 입력: '))
num2 = int(input('숫자2 입력: '))
total = 0

if num1 < num2:
    minV, maxV = num1, num2
else:
    minV, maxV = num2, num1
for n in range(minV, maxV+1):
    total += n
print(f'{minV}부터 {maxV}까지의 합: {total}')
'''


# 문제3.
# 두 정수 사이(두 정수 포함)의 3의 배수들의 합 구하고 출력하기
'''
[실행결과]
숫자1 입력: 3
숫자2 입력: 30
3부터 30 사이의 3의 배수들의 합: 
'''
num1 = int(input('숫자1 입력: '))
num2 = int(input('숫자2 입력: '))

if num1 < num2:
    min_value, max_value = num1, num2
else:
    min_value, max_value = num2, num1

sum = 0
for i in range(min_value, max_value + 1):
    if i % 3 == 0:
        sum += i
print(f'{min_value}부터 {max_value} 사이의 3의 배수들의 합: {sum}')

# 교수님 코드
'''
total = 0
text = ''
for n in range(minV, maxV+1):
    if n % 3 == 0:
        total += n
        text += str(n) + ' '
print(f'{minV}부터 {maxV}사이의 3의 배수들의 합: {total}')
print(text)
'''


# 문제4. 
# 카운트다운
'''
[실행결과]
시작숫자를 입력하세요: 7
7 6 5 4 3 2 1 발사
'''
start_num = int(input('시작 숫자를 입력하세요: '))
result = ''
for i in range(start_num, 0, -1):
    result += str(i) + ' '
print(result + '발사')


# 문제5.
# 74359원을 지폐와 동전으로 교환하려고 한다. 교환된 지폐와 동전 출력하기
# 지폐 오만원, 만원, 오천원, 천원 / 동전 500원, 100원, 10원, 1원
# 반복문 사용하기
money = 74359
items = [50000, 10000, 5000, 1000, 500, 100, 10, 1]

for i in items:
    count = money // i
    money %= i
    end_str = ', ' if i != 1 else ' '

    print(f'{i}원: {count}개', end=end_str)
