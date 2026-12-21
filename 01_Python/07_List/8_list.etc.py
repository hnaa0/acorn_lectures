# 리스트 위치 반환: 리스트.index(값)
fruits = ['melon', 'mango', 'kiwi', 'banana', 'apple']
print(fruits.index('kiwi'))
# print(fruits.index('kakao'))    # 없으면 에러뜸

# 리스트 일치 검사: 비교연산자를 사용해 두 리스트를 비교
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)    # True
print(a >= b)    # True
print(a > b)    # False

# 리스트 조작 함수: min(), max(), sum() 내장함수
print(min(a), max(a), sum(a))

# 아스키코드값 기준으로
a = ['c', 'a', 'A', 'z']    # 'A':65 'a':97
print(min(a), max(a))

# 2차원 리스트: 리스트 안에 리스트
b = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(b)
print(b[1])
print(b[1][-1])

b = [[1, 2, 3], [4, 5], [7, 8, 9, 10]]
print(b)
print(b[1])
print(b[1][-1])

kor = [1, 2, 3]
eng = [4, 5, 6]
math = [7, 8, 9]
names = ['mimi', 'momo', 'nana']
scores = [names, kor, eng, math]
print(scores)