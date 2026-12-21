# 튜플의 패킹(packing)과 언패킹(unpacking)
'''
    - 패킹(packing): 한 데이터에 여러 개의 데이터를 넣는 것
    - 언패킹(unpacking): 한 데이터에서 데이터를 각각 꺼내오는 것
'''

# 패킹
t = 1, 3.14, 'hello'
print(t)

# 언패킹
x, y, z = t
print(x, y, z)

# x, y, z = 1, 2, 3

# 확장된 언패킹
t = (1, 2, 3, 4, 5)
# a, b = t    # 오류 발생: ValueError
# ValueError: too many values to unpack (expected 2, got 5)

a, *b = t
print(a)
print(b)    # b -> 리스트

*a, b = t
print(a)    # a -> 리스트
print(b)

a, *b, c = t
print(a, b, c)

a, b, *c = t
print(a, b, c)

*a, b, c = t
print(a, b, c)

# *a, *b, c = t   # 문법 오류
# print(a, b, c)