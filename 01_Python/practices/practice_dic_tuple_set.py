# [딕셔너리, 튜플, 세트 연습문제]

# 1.
# 딕셔너리를 이용해 사용자로부터 영어단어와 뜻을 입력받아 사전을 구성하고, 
# 사용자가 입력한 단어를 검색하여 뜻을 출력하는 프로그램을 작성하시요
print('1번'.center(20, '-'))
words = {}

while 1:
    eng_word = input('영어 단어 등록(종료는 quit): ')

    if eng_word in words.keys():
        print('이미 등록된 단어입니다.')
        continue
    elif eng_word == 'quit':
        break

    kor_word = input(f'{eng_word}의 뜻 입력: ')
    words[eng_word] = kor_word

while 1:
    eng_word = input('검색할 단어 입력(종료는 quit): ')

    if eng_word == 'quit':
        print('종료합니다')
        break
    if words.get(eng_word) == None:
        print(f'{eng_word}는 사전에 없는 단어입니다.')
        continue

    print(f'{eng_word}의 뜻은 {words[eng_word]}입니다.')


# 2.
# 오류가 발생하는 경우
print('2번'.center(20, '-'))
# 3번 괄호 안맞음
# 4번 '' 짝이 맞지 않아서


# 3. 다음 코드에서 오류가 발생하는 원인은?
print('3번'.center(20, '-'))
'''
t = (1, 2, 3)
t[0] = 'a'
'''
# 튜플은 재할당으로 값을 수정할 수 없음


# 4. 아래 코드의 의미와 t가 바인딩하는 데이터 타입은?
print('4번'.center(20, '-'))
t = 1, 2, 3, 4
# 1, 2, 3, 4로 구성된 튜플.


# 5. 주어진 문제를 해결하기 위한 파이썬 코드 작성
# 5-1. my_variable 이름의 비어있는 튜플 생성
my_variable = tuple()
print('5-1번 ', my_variable, type(my_variable))


# 5-2. 숫자 1이 저장된 튜플을 생성
num1 = (1,)
print('5-2번 ', num1, type(num1))


# 5-3. 변수 t에 'a', 'b', 'c' 세 문자열을 갖는 튜플을 생성
t = ('a', 'b', 'c')
print('5-3번 ', t)


# 5-4. 3)에서 생성한 변수 t가 ('A', 'b', 'c') 튜플을 가리키도록 수정
t = ('A', 'b', 'c')
print('5-4번 ', t)


# 5-5. 다음 튜플을 리스트로 변경
interest = ('삼성전자', 'LG전자', 'SK Hynix')
interest = list(interest)
print('5-5번 ', interest)


# 5-6. 다음 리스트를 튜플로 변경
interest = ['삼성전자', 'LG전자', 'SK Hynix']
interest = tuple(interest)
print('5-6번 ', interest)


# 5-7. (1,2,3) 튜플에 값 4를 추가하여 (1,2,3,4)를 만든 후 출력
tt = (1, 2, 3)
tt = list(tt)
tt.append(4)
tt = tuple(tt)
print('5-7번 ', tt)


# 5-8. 다음 딕셔너리에서 'B'에 해당하는 값 추출하고 삭제
a = {'A': 90, 'B': 80, 'C': 70}
a.pop('B')
print('5-8번 ', a)