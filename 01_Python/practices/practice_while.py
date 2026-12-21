from random import randint

# [while문 연습문제]
# 1-1.
# => 5
num = 0
i = 1
while i < 8:
    if i % 3 == 0:
        break
    i += 1
    num += i
print(num)

# 1-2.
# => 2600

# 2.
# 2 + 4 -> 6

# 3.
# 7을 입력할 때까지 입력을 반복하고 7이 입력되면 종료
value = int(input('숫자 입력: '))

while True:
    if value == 7:
        break

    value = int(input('다시 입력: '))

print('7입력! 종료')


# 4.
# 입력받은 10진수를 2진수로 변환하여 출력하기 (bin 사용x)
num = int(input('십진수 입력: '))

result = ''
while num > 0:
    n = num % 2
    result = str(n) + result
    num //= 2

print(f'0b{result}')


# 5.
# 컴퓨터가 생성한 숫자 맞추기 게임
answer = randint(1, 100)

num = int(input('숫자를 맞혀보세요!(1 ~ 100): '))
while 1:
    if num < answer:
        print('숫자가 낮아요')
    elif num > answer:
        print('숫자가 높아요')
    else:
        print(f'정답입니다! 입력한 숫자는 {answer}입니다')
        break;
    num = int(input('숫자를 다시 입력하세요: '))


# 6.
# 6개 주사위를 동시에 던져 모두 같은 숫자가 나올 때까지 반복.
# 이 때 같은 숫자가 나올 때까지 던진 횟수 출력
'''
[실행결과]
주사위 숫자가 모두 같을 때까지 9609번 던졌어요!
6개 주사위 눈은 모두 6
'''
count = 0
num = 0
while True:
    dice_1, dice_2, dice_3, dice_4, dice_5, dice_6 = \
    randint(1, 6), randint(1, 6), randint(1, 6), randint(1, 6), randint(1, 6), randint(1, 6)

    count += 1
    if dice_1 == dice_2 == dice_3 == dice_4 == dice_5 == dice_6:
        num = dice_1
        break

print(f'주사위 숫자가 모두 같을 때까지 {count}번 던졌어요!\n6개 주사위 눈은 모두 {num}')


# 7.
# 1곡에 2,000원하는 노래방 기계에서 현재 잔액 10000이 소진될 때까지 노래방을 이용하는 프로그램
money = 10000
cost = 2000
count = 0
while 1:
    count += 1
    money -= cost
    print(f'노래를 {count}곡 불렀습니다.')
    if money == 0:
        print(f'잔액이 없습니다. 종료합니다.')
        break
    print(f'현재 {money}원 남았습니다.')