# 리터럴(literal) : 고정된 "값"
#                   변수에 저장되는 값
#                   ex. : x = 100 -> 100이 리터럴
#                         y = 3.14 -> 3.14가 리터럴


# 종류
# : 정수 리터럴, 실수 리터럴, 논리 리터럴, 문자/문자열 리터럴
x = 100
y = 3.14
z = True
w = 'apple'
v = 'a'
u = '''난
사과가
좋아
'''


# 정수 리터럴 : 10진수, 2진수, 8진수, 16진수
#              소수점이 없는 정수


# 실수 리터럴 : 소수점이 있는 실수, e를 포함하는 지수 표현
x2 = 1.234e4 # == 1.234 * 10^4


# 지수 표현 : 매우 큰 수나 매우 작은 수를 정해잔 길이 내에 표현하기 위해서 사용


# 문자/문자열 리터럴 : ' ', " ", ''' ''', """ """


# 논리 리터럴 : True, False 값


# 특수 리터럴 : None
#              값(객체)이 없음
m = None
print(x, type(x)) # int
print(y, type(y)) # float
print(z, type(z)) # bool
print(w, type(w)) # str
print(v, type(v)) # str
print(u, type(u)) # str
print(m, type(m)) # NoneType