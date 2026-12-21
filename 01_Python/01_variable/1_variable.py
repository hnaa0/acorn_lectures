# 주석문 : #으로 시작
# 표현식(expression) : 값, 수식 등으로 이루어진 것 (값을 만들어내는 코드)
# 문장(statement) : 표현식이 하나 이상 모인 것
# 프로그램(program) : 문장이 모인 것
# 키워드(keyword) : 특별한 의미가 부여된 단어
#                  예약어(reserved word)라고도 부름
#                  대소문자 구분
# 식별자(identifier) : 프로그래밍 언어에서 이름 붙일 때 사용사는 단어
#                     변수/상수, 함수, 클래스 등의 이름
#                     규칙 : 키워드 사용 불가, 대소문자 구분
#                            숫자로 시작 불가
#                            특수문자는 _ 만 허용
#                            알파벳 사용이 관례
#                            의미잇는 단어로 할 것
#                     snake case vs. camel case
# 변수(variable)
'''
값을 저장하기 위한 메모리 내의 기억 장소
형식 : 변수이름 = 값
값(객체)이 저장된 메모리의 위치를 가리키는 레퍼런스(reference, 참조주소)
ex : x = 10
     -> 10이라는 정수형 객체(값)가 메모리 어딘가에 저장되어 있고, 저장된 주소를 변수 x가 기억
'''


x = 10
print(x)
print(id(x))

# print(변수) : 변수가 가리키는 값 출력
# id(변수) : 변수가 가리키는 메모리의 주소 반환

# 변수 선언 필요 X
# - 변수에 저장된 값의 유형에 따라 실행 시점에서 동적으로 type(형) 검사 => 동적타이핑(dynamic typing)

# 파이썬 변수의 특징
'''
이름이 있다
객체가 저장된 주소값이 저장됨
변수의 자료형이 정해져 있지 않음 => 변수는 객체를 가리키고 객체는 어떤 자료형이든 가질 수 있음
변수에는 다른 값을 저장할 수 있음 => 값 변경 가능 => '변수'라고 부름
'''


x = 10
print(type(x), x, id(x))
x= 3.14
print(type(x), x, id(x))
x = "apple"
print(type(x), x, id(x))
x = True    # 논리값 False or True
print(type(x), x, id(x))



# 변수명(식별자 규칙 적용)
'''
대소문자 구분
변수명은 영문자와 숫자, _ 로만 구성
변수명 중간에 공백 불가(공백 사용 시 두 개의 식별자로 인식)
snake case : hello_world
camel case : helloWorld
'''


# 변수 사용(1) : 변수 = 값
# 변수는 값을 대입하면 사용 가능
fruit = "apple"
print(fruit)
print(fruit, type(fruit), id(fruit))

# 변수 사용(2) : 변수 = 변수
x = fruit
print(x, type(x), id(x))

# 변수 사용(3) : 변수에는 숫자와 변수의 연산을 넣을 수 있음
x = 10
y = 100
z = x + y
print(z, type(z), id(z))

# 변수 사용(4) : 여러 개의 변수에 한 개의 값 저장
var1 = var2 = var3 = var4 = 100
# var4 = 100
# var3 = var4
# var2 = var3
# var1 = var2
print(id(var1))
print(id(var2))
print(id(var3))
print(id(var4))

# 변수 사용(5) : 변수에 연산 결과를 자신의 값으로 다시 대입
print("var1", var1)
var1 = var1 + 200
print("var1", var1)

# 변수 사용(6) : 동적타이핑
# 변수의 데이터 형식이 값을 넣는 순간마다 변경될 수 있는 구조
x = 10
x = 7.5

# 변수 사용(7) : =(대입연산자)의 왼쪽에는 무조건 변수만 올 수 있음
#               = 오른쪽에는 무엇이든(변수, 값, 수식, 함수, 클래스 등) 올 수 있음
#               10 = 100 => 절대 불가 

# 변수 사용(8) : 여러 개의 변수에 여러 개 값 저장
a, b, c, d = 1, 2, 3, 4
print(a, b, c, d)

