# 문자열(string): 문자의 나열
#                문자열 생성: ' ' 또는 " ", ''' ''', """ """
'''
    문자열 특징
        - 순서를 갖는 시퀀스(sequence) 자료형
        - 각 요소를 인덱스(index)를 사용하여 참조
        - 가장 많이 사용하는 자료형
    문자열의 연산(시퀀스형 자료형에 공통된 연산)
        * 시퀀스형 자료: 문자열, 리스트, 튜플
        
        - 인덱싱(indexing): 문자열변수명[k] => k번 위치의 값을 가져옴
        - 슬라이싱(slicing): 문자열변수명[start:stop+1:step] => start부터 stop까지의 step 간격의 인덱스의 문자만만 가져옴
        - 연결하기(concatenate): + 연산자 => 두 문자열을 하나의 문자열로 연결
        - 반복하기: * 연산자 => 여러 번 반복해서 하나의 문자열로 결합
        - 멤버검사: in 연산자 => 어떤 문자가 있는지 검사 True / False
        - 길이정보: len() 함수 => 문자열의 길이
'''


# 인덱싱(indexing): 한 글자를 가져옴
text = 'python'
print(f'text[2] => {text[2]}')
print(f'text[-1] => {text[-1]}')
print(f'text[0] => {text[0]}')
print(f'text[-3] => {text[-3]}')
print(f'text[4] => {text[4]}')
print()

# text[0] = 'P' # 에러 -> 문자열은 값 변경 불가(immutable)
text = 'Python'
print(text)


# 슬라이싱(slicing): 부분 문자열을 가져옴
'''
    [시작:끝]
    [시작:끝:간격]
    [시작:]
    [:끝]
'''

text = 'Python Programming'
print(f'text[3:8] => {text[3:8]}')
print(f'text[3:] => {text[3:]}')
print(f'text[:8] => {text[:8]}')
print(f'text[3:10:2] => {text[3:10:2]}')
print(f'text[:] => {text[:]}')
print(f'text[::2] => {text[::2]}')
print(f'text[::-1] => {text[::-1]}')

print(type(text), type(text[-1]), type(text[3:8]))

text2 = text[:]
print(id(text), id(text2))
text= 'gggg'
print(text, text2)


# 연결하기: + 연산자 사용
# +연산은 좌우항의 데이터 유형이 동일해야 함
name = '홍길동'
addr = '마포구 서교동'
result = f'{name} + {addr} => {name + " " + addr}'
print(result)


# 반복하기: * 연산자 사용
greeting = 'hi!'
print(greeting * 10)
print('*' * 10)


# 길이정보: len()함수
text = 'Python Programming'
print(f'"{text}"의 문자열 길이는 {len(text)}')


# 멤버검사: in / not in 연산자 => 연산의 결과는 논리값 True, False
print('p' in text) # 소문자 p 없음 -> False
print('P' in text) # 대문자 P 있음 -> True

print('p' not in text) # -> True


# 문제1.
# 다음의 문자열의 모든 글자 뒤에 $를 붙여서 출력하기
text = 'Python Programming'
'''
[실행결과]
P$y$t$h$o$n$ $P$r$o$g$r$a$m$m$i$n$g$
'''
# [방법1]: 새로운 문자열 생성
result = ''
for i in text:
    result += i + '$'
print(result)

# [방법2]: 출력만
for ch in text:
    print(ch, end='$')
print()


# 문제2.
# 문자열의 짝수번쨰 글자는 모두 #으로 변경하여 출력하기
text = '파이썬은재미있어요'
'''
[실행결과]
파#썬#재#있#요
'''
# [방법1]
text_length = len(text)
result = ''
for i in range(text_length):
    if i % 2 == 1:
        result += '#'
    else:
        result += text[i]
print(result)

# [방법2]
temp = ''
for idx in range(text_length):
    temp += '#' if idx % 2 != 0 else text[idx]
print(temp)

# [방법3]
temp = ''
for ch in text[::2]:
    temp += ch + '#'
print(temp[:-1])



# 문제3.
# 입력받는 문자열을 거꾸로 출력하기 ([::-1] 사용하지 말기)
'''
[실행결과]
문자열을 입력하세요: 파이썬
썬이파
'''
text = input('문자열을 입력하세요: ')

# [방법1]
text_length = len(text)
result = ''
for i in range(text_length):
    result = text[i] + result
print(result)

# [방법2]
n = len(text)
i = 1
temp = ''
while i <= n:
    temp += text[i * -1]
    i += 1
print(temp)

# [방법3]
num = len(text)
answer = ''
for i in range(1, num + 1):
    answer += text[i * -1]
print(answer)