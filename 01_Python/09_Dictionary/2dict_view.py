# 딕셔너리 뷰(view)
'''
    - 뷰: 딕셔너리의 요소들을 동적으로 볼 수 있게 하는 객체
    - keys(): key에 대한 딕셔너리 뷰 반환
    - values(): values에 대한 딕셔너리 뷰 반환
    - items(): 항목(key: value)들의 딕셔너리 뷰 반환
'''

# keys()
d = {'one': 1, 'two': 2, 'three': 3}
print(d)

keys = d.keys()
print(keys, type(keys))

d['four'] = 4
print(d.keys(), type(keys))


# values()
values = d.values()
print(values, type(values))

for key in keys:
    print(key)

for value in values:
    print(value)


# items()
items = d.items()
print(items, type(items))

for item in items:
    print(item)


# 문제1.
# 다음과 같은 자료를 갖는 딕셔너리를 생성하시오.
'''
키          값
----------------
학번        1000
이름        홍길동
학과        컴퓨터학과
성별        남
'''
std = {'학번': 1000, '이름': '홍길동', '학과': '컴퓨터학과', '성별': '남'}
print(std)

# 생성한 딕셔너리에 '연락처'가 010-111-1111 추가
std['연락처'] = '010-111-1111'
print(std)


# 학과의 값을 'AI학과'로 수정
std['학과'] = 'AI학과'
print(std)


# 키 '학과'를 삭제
del(std['학과'])
print(std)


# 문제2.
# 키보드로 다음과 같이 한 학생의 정보를 입력하여 학생 딕셔너리를 생성
'''
[실행결과]
이름: '방자'
나이: 20
학과: 'AI학과'
'''

keys = ['이름', '나이', '학과']
std = {}

for item in keys:
    answer = input(f'{item}: ')
    answer = int(answer) if answer.isdigit() else answer
    std[item] = answer
print(std)

# 교수님 코드
'''
[방법1]
student = {}    # dict()
name = input(f'이름: ')
age = input(f'나이: ')
dept = input(f'학과: ')
stduent['이름'] = name
stduent['나이'] = age
stduent['학과'] = dept
print(student)


[방법2]
student = dict()
keys = ('이름', '나이', '학과')
for key in keys:
    student[key] = input(f'{key}: ')
print(student)
'''


# 문제3.
# 5명 학생의 정보를 2번과 같이 입력받아 생성하여 저장

keys = ['이름', '나이', '학과']
std_list = []

for i in range(5):
    std = {}
    for item in keys:
        answer = input(f'{item}: ')
        answer = int(answer) if answer.isdigit() else answer
        std[item] = answer
    std_list.append(std)

print(std_list)

# 교수님 코드
'''
[방법1] 딕셔너리 하나 당 한 학생의 정보를 담도록, 
        딕셔너리를 요소로 갖는 리스트 생성
students = []
keys = ('이름', '나이', '학과')

for i in range(5):
    student = dict()
    for key in keys:
        student[key] = input(f'{key}: ')
        students.append(student)
print(students)


[방법2] 학생들의 정보를 딕셔너리로 저장
        키의 값을 리스트로 갖도록 구성
        => 데이터 분석에서 좀 더 많이 사용하는 구조
students = dict()
keys = ('이름', '나이', '학과')

for key in keys:
    students[key] = []
print(students)

for i in range(5):
    for key in keys:
        value = input(f'{key}: ')
        students[key].append(value)
print(students)
'''