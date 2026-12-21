# 집합 연산 & 메서드

s1 = {1, 2, 3}
s2 = {3, 6, 1}
# print(s1 + s2)    # + 연산 불가

# 집합 요소 추가: add(), update()
'''
    - add(element): add an element to a set
    - update(set): update the set, adding elements from all others
'''
s1.add(13)
print(s1)

s1.update(s2)
print(s1)


# 집합 요소 삭제: clear(), discard(), pop(), remove()
s1.clear()
print(s1)

s1 = {1, 2, 3, 6, 13}
s1.discard(3)
print(s1)

s1.discard(30)    # 삭제하려는 요소가 없어도 문제 없음
print(s1)

s1.remove(6)
print(s1)

# s1.remove(60)    # 삭제하려는 요소가 없으면 KeyError 발생
# print(s1)

# pop(): 집합의 요소 하나는 반환하고 삭제, 비어있는 경우 삭제할 때 오류 발생
print(s1.pop())
print(s1)


s1 = {1, 2, 3}
s2 = {3, 6, 1}
# 합집합: A|B, A.union(B)
print(s1 | s2)
print(s1.union(s2))

print(s2 | s1)
print(s2.union(s1))

# 교집합: A&B, A.intersection(B)
print(s1 & s2)
print(s1.intersection(s2))

print(s2 & s1)
print(s2.intersection(s1))


# 차집합: A-B, A.difference(B)
print(s1.difference(s2))
print(s1 - s2)

print(s2 - s1)
print(s2.difference(s1))