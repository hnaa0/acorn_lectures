# 리스트 복사
names = ['김', '이', '홍', '박', '최', '성']

a = 10
b = a
print(a, b, id(a), id(b))
a = 20
print(a, b, id(a), id(b))

# 얕은 복사(shallow copy)
print('얕은 복사'.center(20, '-'))
new_names = names
print(names, id(names))
print(new_names, id(new_names))

names[1] = '선우'
print(names, id(names))
print(new_names, id(new_names))


# 깊은 복사(deep copy)
print('깊은 복사'.center(20, '-'))
new_names2 = list(names)
print(names, id(names))
print(new_names2, id(new_names2))

names[-1] = '허'
print(names, id(names))
print(new_names2, id(new_names2))