# break / continue 문: 반복문의 흐름을 제어

# break문: 반복을 논리적으로 빠져나가기 위해 사용


# 문제1.
# 'x'가 입력될 때까지 반복
'''
[실행결과]
반복 수행되는 문장입니다.
종료하려면 x 입력: y
반복 수행되는 문장입니다.
종료하려면 x 입력: a
반복 수행되는 문장입니다.
종료하려면 x 입력: x
종료했습니다.
'''

while True:
    print('반복 수행되는 문장입니다.')
    value = input('종료하려면 x 입력: ')

    if value == 'x':
        break

print('종료했습니다.')


# continue문: 반복문 수행 중에 현재 시점에서 중단하고 다음 반복을 계속 수행


# 문제1.
# 1 ~ 10 사이의 홀수만 출력

# for문
for i in range(1, 11, 2):
    print(i, end=' ')
print()

# while문
i = 1
while i < 11:
    print(i, end=' ')
    i += 2
print()


# 문제2.
# 1 ~ 10 사이의 숫자 중 짝수면 반복문을 중단하고 그 다음 반복으로
i = 0
while i < 10:
    i += 1

    if i % 2 == 0:
        continue
    print(i, end=' ')
print()