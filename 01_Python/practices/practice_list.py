from random import randint
# [리스트 연습문제]

# 1-1

# 1-2.

# 1-3.

# 1-4.

# 1-5.

# 1-6.

# 1-7.

# 1-8.
['orange', 'strawberry', 'melon']

# 1-9.
['Hankook', 'is', 'academic', 'located', 'South Korea']

# 2.
# 3번 둘다 str

# 3.
# week1 + week2


# 4-1.
# 회원 이름을 입력받아 회원 명단 리스트를 생성하고, 회원명단 리스트의 내용을 출력하는 코드 완성
'''
[출력결과]
회원 입력: 홍길동
회원 입력: 이몽룡
회원 입력: 성춘향
회원 명단: 홍길동 이몽룡 성춘향
'''
print('4-1번'.center(20, '-'))

members = []
result = '회원 명단: '
while True:
    name = input('회원 입력 (엔터키 누르면 종료): ')
    if name.strip() == '':
        break
    members.append(name)

for i in members:
    result += i + ' '

print(result if len(members) > 0 else '등록된 회원이 없습니다')


# 4-2.
# 상품을 리스트에 추가하고 엔터키를 누르면 입력이 종료되고 등록된 상품 리스트를 출력하는 코드 작성
'''
[출력결과]
상품 등록 (엔터키 누르면 종료): 노트북
상품 등록 (엔터키 누르면 종료): 마우스
상품 등록 (엔터키 누르면 종료): 키보드
상품 등록 (엔터키 누르면 종료):
등록된 상품: 노트북 마우스 키보드
'''
print()
print('4-2번'.center(20, '-'))

items = []
result = '등록된 상품: '
while True:
    el = input('상품 등록 (엔터키 누르면 종료): ')
    if el.strip() == '':
        break
    items.append(el)

for i in items:
    result += i + ' '

print(result if len(items) > 0 else '등록된 상품이 없습니다')


# 4-3.
# 학생들의 점수를 내림차순으로 정렬해 출력하는 코드 작성
print()
print('4-3번'.center(20, '-'))
scores = []
count = 0
students = int(input('학생 수 입력: '))

for i in range(students):
    s = int(input(f'학생{i+1} 점수 입력: '))
    scores.append(s)
    if s >= 80:
        count += 1

total = sum(scores)
avg = total / len(scores)
scores.sort(reverse=True)

print(f'총점: {total}')
print(f'평균: {avg:.2f}')
print(f'80점 이상 학생: {count}명')
print(f'점수 내림차순 정렬: {scores}')


# 4-4.
# 사자성어 맞추기 게임 작성
# [조건]
# 사자성어와 관련 뜻은 리스트 2개로 작성
# 사자성어를 맞출 때까지 계속
print()
print('4-4번'.center(20, '-'))

names = ['개과천선', '구사일생', '군계일학', '무용지물', '동고동락', \
        '유비무환', '입신양명', '괄목상대', '막역지우', '고장난명']
means = ['잘못을 고치고 옳은 길에 들어섬', '죽일 고비를 여러번 겪으며 살아나다', \
         '평범한 사람 가운데 뛰어난 사람', '아무짝에나 쓸모 없는 것', '고통과 즐거움을 함께 한다', \
        '미리 준비해두면 근심 걱정이 없다', '사회적으로 인정받고 출세하여 이름을 세상에 드날림', \
        '다른 사람의 학식이나 업적이 크게 진보한 것을 말함', '생사를 같이 할 수 있는 친밀한 벗', \
        '상대 없이 혼자서는 어떤 일을 이룰 수 없다']

print('사자성어 맞추기 게임을 시작합니다')
print('-'*30)

random_num = randint(0, len(names))
selected_name = names[random_num]
selected_means = means[random_num]

while 1:
    print(selected_means)
    answer = input(f'이 말의 사자성어는?: ')

    if answer == selected_name:
        print()
        print('맞습니다.. 게임을 종료합니다.')
        break

    print()
    print('틀렸습니다.. 다시 도전!')
    print()
