# 상수(constant) : 상수는 변경되지 않는 값
#                  파이썬에서는 상수 형식이 따로 없으나, 상수처럼 사용하도록 변수의 값을 고정
#                  상수로 사용하는 이름은 대문자로 표기 -> 변수와 구분하기 위해
#                  ex. : TAX_RATE = 0.33


# 연습문제1. 원의 면적 구하기
# 원주율을 상수로 저장하고, 반지름 값을 변수로 주어서 원의 면적 계산하고 출력하기
PI = 3.141592
r = 5
result = r * r * PI
print(result)
print('1. 반지름= %d, 면적= %.4f' %(r, result))
print('2. 반지름: {0:d}, 면적: {1:.4f}'.format(r, result))
print('3. 반지름이', format(r, 'd'), ', 원의 면적은', format(result, '.4f'))
print(f'4. 반지름: {r}, 면적: {result:.4f}')


# 연습문제2. 원리금 계산하기
# 잔고(deposit)가 10만원인 경우 이자액과 이자가 더해진 잔고 계산하고 출력하기
INT_RATE = 0.03
deposit = 100000
int_value = deposit * INT_RATE
result = deposit + int_value
print(int_value, result)
print(f'1. 이자액= {int_value}, 총 잔고= {result}')
print('2. 이자액: {0:.1f}, 총 잔고: {1:.1f}'.format(int_value, result))
