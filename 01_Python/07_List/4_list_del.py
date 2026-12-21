# 리스트 요소 삭제: del() 함수

names = ['김', '이', '홍', '박', '최', '성']
print(names)

# del(리스트요소) 함수를 사용
del(names[1])
print(names)

del(names[3:])
print(names)

# [] 연산자를 이용하여 리스트의 특정 요소 삭제
names = ['김', '이', '홍', '박', '최', '성']
print(names[1:4])
names[1:4] = []
print(names)

# 리스트 자체 삭제
# 1) del()함수 사용: 메모리에서 제거
a = [10, 20, 30]
del(a)
# print(a)    # NameError: name 'a' is not defined

# 2) None을 대입: None 유형으로 변경
b = [10, 20, 30]
b = None
print(b)    # None

# 3) []을 대입: 빈 리스트로 변경
c = [10, 20, 30]
c = []
print(c)    # []