# 딕셔너리 관련 주요 메서드
'''
    - keys():
    - values():
    - items():
    - get(키[, x]): 지정한 키의 값을 반환(키가 없으면 x를 반환)
    - setdefault(키[, x]): get() 메서드와 같은 역할, 키에 해당하는 값이 없으면 그 값을 설정
    - copy(): 딕셔너리 내용을 새로운 딕셔너리에 복사
                ex. 새딕셔너리 = 딕셔너리.copy()
    - update(): 딕셔너리b의 모든 항목을 딕셔너리a에 갱신
                ex. 딕셔너리a.update(딕셔너리b)
    - pop(키): 키 항목의 값을 반환하고 딕셔너리에서 제거
    - popitem(): (키, 값) 튜플 항목을 반환하고 딕셔너리에서 제거
    - clear(): 딕셔너리의 모든 항목을 삭제
'''

# get(키[, x]): 지정한 키의 값을 반환(키가 없으면 x를 반환)
d = {'one': 1, 'three': 3, 'two': 2}
print(d)

value = d['two']
print(value)
value = d.get('two')
print(value)

# []를 사용하여 딕셔너리의 키를 접근할 때 키가 없으면 오류 발생
# value = d['four']    # KeyError 발생
# print(value)

# get()을 사용하여 키를 접근할 때 키가 없으면 None 반환
value = d.get('four')
print(value)

value = d.get('four', 4)
print(value)
print(d)


# setdefault(키[, x]): get() 메서드와 같은 역할
#                      키가 없는 경우 지정한 값을 갖는 요소를 추가
value = d.setdefault('four')
print(value)
print(d)

value = d.setdefault('five', 5)
print(value)
print(d)


# copy(): 딕셔너리 내용을 새로운 딕셔너리에 복사
d2 = d.copy()
print(d)
print(d2)
d['six'] = 6
print(d) 
print(d2)


# update(): 딕셔너리b의 모든 항목을 딕셔너리a에 갱신
#           ex. 딕셔너리a.update(딕셔너리b)
print('d =>', d)
d3 = {'nine': 9, 'ten': 10}
print('d3 =>', d3)

d.update(d3)
print('d =>', d)

d.update({'two': 20, 'nine': None})
print('d =>', d)


# pop(키): 키 항목의 값을 반환하고 딕셔너리에서 제거
value = d.pop('nine')    
# value = d['nine']
# del(d['nine'])
print('d =>', d)


# popitem(): (키, 값) 튜플 항목을 반환하고 딕셔너리에서 제거
key, value = d.popitem()
print(key, value)
print('d =>', d)


# clear(): 딕셔너리의 모든 항목을 삭제(d라는 객체는 남아있음)
d.clear()
print(d)

# del(d)    # 메모리에서 딕셔너리 객체 제거

print('-' * 20)

# 문제1.
# 다음의 딕셔너리를 이용하여 학생 성적 출력하기
students = {'lee': 96, 'choi': 85, 'bang': 100}

# 1-1. 모든 학생 출력
for key in students:
    print(f'{key} ({students[key]}점)')

# 교수님코드
'''
for name, score in students.items():
    print(name, score)
'''


# 1-2. 평균 점수 계산
total = 0
for key in students:
    total += students[key]
print(f'평균 {total / len(students):.2f}점')

# 교수님코드
'''
total = 0
for score in students.values():
    total += score
print(f'총점: {total}, 평균: {total / len(students):.1f}')
'''


# 1-3. 최고 점수 학생 이름 출력
top_value = 0
top_std = ''
for name, score in students.items():
    if score > top_value:
        top_value = score
        top_std = name
print(top_std)


# 교수님코드
# 방법1. 딕셔너리의 뷰 메서드 활용
scores = list(students.values())
print(scores)

max_value = scores[0]
for i in range(1, len(scores)):
    if max_value < scores[i]:
        max_value = scores[i]
print(max_value)

# 방법1. 딕셔너리의 뷰 메서드 활용
max_val = max(students.values())
print(f'max(students.values()) => {max_val}')

for name in students.keys():
    if students.get(name) == max_val:
        print(name)

# 방법2. 내장함수 max(딕셔너리, key=딕셔너리.get)를 활용
print(max(students, key=students.get))

# 방법3.
max_val = max(students.values())
for std in students:
    if students[std] == max_val:
        print(std)


# 1-4. 'bang' 학생의 점수를 90으로 수정
students['bang'] = 90
print(students)


# 1-5. 'lee'학생 삭제
del(students['lee'])
print(students)

students = {'lee': 96, 'choi': 85, 'bang': 100}

for i in range(len(students)):
    name, score = students.popitem()
    print(f'{i+1}: {name}, {score}')
print(students)