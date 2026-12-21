# 자료 형변환

# 형변환 함수
'''
    - int(문자열) : 문자열을 정수로 변환
    - float(문자열) : 문자열을 실수로 변환
    - str(정수 or 실수) : 숫자를 문자열로 변환
'''
age = 30
name = 'mimi'
weight = 55
print(f'{name}의 나이는 {age}입니다')
print(name + '의 나이는 ' + str(age) + '입니다')
print(name + '의 몸무게는 ' + str(weight) + '입니다')

age = '40'
weight = '60.8'
print(name + '의 10년 뒤 나이는?', int(age) + 10)
print(f'{name}은 체중이 10kg 감량되어 현재 {float(weight) - 10}kg이다')


# int(문자열, base=진수) : base로 지정된 진수의 문자열을 10진수 변환
number = 'ff'
print(f'16진수 {number}는 10진수 {int(number, base=16)}')

number = '123'
print(f'{number}는 10진수 {int(number, base=10)}')
print(f'{number}는 10진수 {int(number, base=8)}')
print(f'{number}는 10진수 {int(number, base=16)}')

number = '101011'
print(f'{number}는 10진수 {int(number, base=2)}')
print(f'{number}는 10진수 {int(number, base=8)}')
print(f'{number}는 10진수 {int(number, base=16)}')