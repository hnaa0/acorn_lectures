# [for문 연습문제]
# 1.
# 적당한 수입니다

# 2.
# ['12','34','56']

# 3.


# 4.
# 986531

# 5.
# 5 3 1 -1 -3 -> -5

# 6.
# apple

# 7.
# 0


# 8.
# 월별 매출 합계와 평균계산
'''
[출력 예시]
전체 매출 합계 : 8,910,000원
월평균 매출 : 1485,000원
150만원 이상인 달 : 2개월
'''

sales = [1200000, 1350000, 980000, 1520000, 1680000, 1430000]

total = 0
count = 0
for i in sales:
    total += i
    if i >= 1500000:
      count += 1
avg = total / len(sales)

print(f'전체 매출 합계: {format(total, ',')}원')
print(f'전체 매출 합계: {total:,}원')
print(f'월평균 매출: {format(avg, ',')}원')
print(f'월평균 매출: {avg:,}원')
print(f'150만원 이상인 달: {count}개월')


# 9-1.
# 별찍기
for i in range(5, 0 ,-1):
    print('*' * i)


# 9-2.
# 피라미드모양 별찍기
for i in range(1, 10, 2):
    print(' ' * ((9 - i) // 2), end='')
    print('*' * i)

'''
[교수님코드]
for i in range(1, 6):
    print(' ' * (5 - i), end='')
    print('*' * (2 * i - 1), end='')
    print()
'''


# 10.
# 피보나치 수열 만드는 프로그램.
# 피보나치 수열은 0과 1로 시작되며 다음 피보나치 수는 바로 앞의 두수의 합이 된다. 
# 0부터 시작되는 피보나치 수열은 키보드로 입력한 정수만큼 생성한다.
num = int(input('생성할 피보나치의 개수?: '))

x = 0
y = 1
for i in range(0, num+2):
    print(x, end=' ')
    z = x + y
    x = y
    y = z

print()

'''
[교수님코드]
# 방법1. 단순 프린트
a = b
b = 1
print(a, b, end=' ')
for i in range(n):
    n = a + b
    print(n, end=' ')
    a, b = b, n
print()

# 방법2. 리스트에 넣는 방법
fibo = [0, 1]
for i in range(num):
    fibo.append(fibo[i] + fibo[i+1])
print(fibo)
'''

'''
i = 0
print x => 0
z = x + y => 0 + 1 => 1
x = y => 1
y = z => 1

i = 1
print x => 1
z = x + y => 1 + 1 => 2
x = y => 1
y = z => 2

i = 2
print x => 1
z = x + y => 1 + 2 => 3
x = y => 2
y = z => 3

i = 3
print x => 2
z = x + y => 2 + 3 => 5
x = y => 3
y = z => 5

i = 4
print x => 3
z = x + y => 3 + 5 => 8
x = y => 5
y = z => 8

'''


# 11.
# 10개의 정수를 입력받아서 양, 음, 0의 개수 출력
plus = 0
minus = 0
zero = 0

for i in range(0, 10):
    num = int(input(f'숫자{i}입력: '))

    if num > 0:
        plus += 1
    elif num < 0:
        minus += 1
    else:
        zero += 1
print('---------------')
print(f'양수: {plus}개\n음수: {minus}개\n0  : {zero}개')