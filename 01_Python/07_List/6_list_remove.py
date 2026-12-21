# 리스트 요소 삭제(제거)

# 리스트.remove(값) => 값이 여러 개여도 첫 번째 값만 제거
fruits = ['apple', 'banana', 'coconut', 'melon', 'kiwi', 'mango']
fruits.remove('apple')
print(fruits)

fruits = ['apple', 'banana', 'apple', 'coconut', 'apple', 'apple', 'melon', 'kiwi', 'mango']
fruits.remove('apple')
print(fruits)

# 모든 'apple' 삭제
n = fruits.count('apple')
for i in range(n):
    fruits.remove('apple')
    print(fruits)

# 리스트.pop() => 마지막 요소를 반환하고 리스트에서 제거
sel_fruit = fruits.pop()
print(sel_fruit)
print(fruits)

fruits = ['apple', 'banana', 'apple', 'coconut', 'apple', 'apple', 'melon', 'kiwi', 'mango']
for i in range(len(fruits)):
    fruits.pop()
    print(fruits)

# 리스트.pop(인덱스) => 인덱스의 요소를 반환하고 리스트에서 제거
fruits = ['apple', 'banana', 'apple', 'coconut', 'apple', 'apple', 'melon', 'kiwi', 'mango']
print(fruits.pop(4))
print(fruits)