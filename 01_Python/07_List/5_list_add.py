# 요소 추가

# 리스트.append(): 리스트의 맨 뒤에 요소 추가
fruits = ['apple', 'banana', 'melon', 'kiwi']
fruits.append('mango')
print(fruits)

fruits.append(['kakao', 'berry'])
print(fruits)

# 리스트.insert(위치, 값): 특정 위치에 값을 추가(삽입)
fruits.insert(2, 'coconut')
print(fruits)
fruits.insert(-1, 'coconut')
print(fruits)
fruits.insert(len(fruits), 'banana')
print(fruits)

# 리스트 확장: 리스트.extend(리스트)
#   - 이전 리스트에 요소들을 추가하여 확장된 리스트로 반환
fruits = ['apple', 'banana', 'melon', 'kiwi']
fruits.extend(['kakao', 'berry'])
print(fruits)
