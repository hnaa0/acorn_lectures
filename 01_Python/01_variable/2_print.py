# print() : 출력함수(내장(built-in)함수)

print('welcome')
print("hi", "python")
print('apple', 'banana', 'carrot', sep='+')

addr = '서울시'
text = addr + '서교동' + '에이콘'
# 변수 + 값, 변수 + 변수 : 변수는 문자열형인 경우 하나의 문자열로 결합
print(text)


# 문제 : 자신의 이름과 나이 출력하기
#       이름과 나이는 변수로 저장
my_name = '황나영'
age = 31
print('이름:', my_name, "나이:", age)


print('이름:' + my_name + " 나이:" + str(age)) # 방식1


# 포맷 문자열 코드 사용 : %s, %f, %d, %c, %x, %% # 방식2
# %s : 문자열
# %d : 정수형
# %f : 실수형
# %c : 문자
# %o : 8진수 정수
# %x : 16진수 정수
result = '이름은: %s, 나이는: %d' %(my_name, age)
print(result)


num1 = 10
num2 = 3.141592

# format(변수, 형식) 함수
print(format(num1, '10d'))
print('%10d' % num1)

print(format(num2, 'f'))
print('%f' % num2)
print(format(num2, '15.2f')) #전체 15자리 중에 소수점둘째자리까지
print('%.2f' % num2)


# 문자열.format()
print('num1={0} num2={1}'.format(num1, num2)) # {} 안에 비워두면 알아서 순서대로 채워짐
print('num1={1:.2f} num2={0:3d}'.format(num1, num2))


# fstring을 이용한 포맷 : f'{변수:포맷서식} {}'
print(f'num2={num2: 5.2f}, num1={num1:3d}')

