# 문자열 관련 메서드(method)_
# 메서드?: 객체의 함수
#         객체명.메서드이름()

'''
- 문자열 대소문자 변환: upper(), lower(), swapcase(), title(), capitalize()
- 문자열 검색: count(), find(), rfind(), index(), rindex(), startswith(), endswith()
- 문자열 편집 & 치환: strip(), rstrip(), lstrip(), replace()
- 문자열 분리 & 결합: split(), rsplit(), join(), splitlines()
- 문자열 정렬: ljust(), rjust(), center()
- 문자열 판단: isdigit(), isnumeric(), isdecimal(), isalpha(), isalnum(), islower(), isupper(),
            isspace(), istitle(), isidentifier()
'''


# 문자열 대소문자 변환: upper(), lower(), swapcase(), title(), capitalize()
print('# 문자열 대소문자 변환')
text = 'I like python programming'
print(f'text: {text}')
result = text.upper()
print(f'text.upper() => {result}')
result = text.lower()
print(f'text.lower() => {result}')
result = text.title()
print(f'text.title() => {result}')
result = text.capitalize()
print(f'text.capitalize() => {result}')
result = text.swapcase()
print(f'text.swapcase() => {result}')
print('-'*30)
print()


# 문자열 검색: count(), find(), rfind(), index(), rindex(), startswith(), endswith()
print('# 문자열 검색')
text = 'I like programming, I like swimming'
print(f'text: {text}')
result = text.count('like')
print(f'text.count("like") => {result}')
result = text.find('like')  # like가 시작되는 인덱스 반환
print(f'text.find("like") => {result}')
result = text.rfind('like')  # like가 시작되는 인덱스를 문장의 뒷부분에서 찾아서 반환
print(f'text.rfind("like") => {result}')
result = text.find('like', 3)  # 인덱스 3 이후부터 like가 시작되는 인덱스 반환
print(f'text.find("like", 3) => {result}')

result = text.index('like')  # find와 동일 기능
print(f'text.index("like") => {result}')
result = text.rindex('like')
print(f'text.rindex("like") => {result}')

# index는 찾는 값이 없으면 valueError 뜨고, find는 -1 반환 
# result = text.index('swarm')
# print(f'text.index("swarm") => {result}')
result = text.find('swarm')    # 찾는 문자열이 없는 경우 -1 반환
print(f'text.find("swarm") => {result}')
result = text.startswith('I')    # 문자열이 지정된 문자열로 시작되는지 => 논리값 반환
print(f'text.startswith("I") => {result}')
result = text.startswith('swim')    # 문자열이 지정된 문자열로 시작되는지 => 논리값 반환
print(f'text.startswith("swim") => {result}')
result = text.endswith('ing')    # 문자열이 지정된 문자열로 끝나는지 => 논리값 반환
print(f'text.endswith("ing") => {result}')
print('-'*30)
print()


# 문자열 편집 & 치환: strip(), rstrip(), lstrip(), replace()
print('# 문자열 편집 & 치환')
text = '    I like programming, I like swimming, I like 사과~~~~      '
result = text.strip()   # 앞뒤의 공백 제거
print(f'text.strip() => {result}')
result = text.lstrip()   # 앞의 공백 제거
print(f'text.lstrip() => {result}')
result = text.rstrip()   # 뒤의 공백 제거
print(f'text.rstrip() => {result}')

text = '><span><> <>ㅎㅎ 파이썬 만세 <>'
print(f'text: {text}')
result = text.strip('<>')
print(f'text.strip("<>") => {result}')
result = text.replace('ㅎ', '')
print(f'text.replace("ㅎ", "") => {result}')
print('-'*30)
print()


# 문자열 분리 & 결합: split(), rsplit(), join(), splitlines()
print('# 문자열 분리 & 결합')
text = '    I like programming, I like swimming, I like 사과~~~~      '
print(f'text: {text}')
result = text.split()   # 공백을 기준으로 문자열을 분리하여 공백이 아닌 문자열들의 리스트를 반환
print(f'text.split() => {result}')
result = " ".join(result)   # join 앞에 지정한 문자열로 문자열 리스트를 하나의 문자열로 결합
print(f'result.join("result") => {result}')
result = text.split()
result = "-".join(result)   # join 앞에 지정한 문자열로 문자열 리스트를 하나의 문자열로 결합
print(f'"-".join(result) => {result}')

result = text.split(',')
print(f'text.split(",") => {result}')

text = 'abcd.txt'   # 파일명과 확장자를 분리할 때 사용 가능
result = text.split('.')
print(f'text.split(".") => {result}')

text = 'one:two:three:four:five'
result = text.split(':')
print(f'text.split(":") => {result}')
result = text.split(':', 2)
print(f'text.split(":", 2) => {result}')


text = '''    I like programming, 
I like swimming, 
I like 사과~~~~      '''
print(f'text: {text}')
result = text.splitlines()   # 공백을 기준으로 문자열을 분리하여 공백이 아닌 문자열들의 리스트를 반환
print(f'text.splitlines() => {result}')

print('-'*30)
print()


# 문자열 정렬: ljust(), rjust(), center()
print('# 문자열 정렬')
text = 'I like programming,'
print(f'text: {text}, len(text): {len(text)}')
result = text.center(30)
print(f'text.center(30) => {result}|')
result = text.rjust(30)
print(f'text.rjust(30) => {result}|')
result = text.ljust(30)
print(f'text.ljust(30) => {result}|')
result = text.center(30, '*')
print(f'text.center(30, "*") => {result}|')
result = text.rjust(30, '#')
print(f'text.rjust(30, "#") => {result}|')
print('-'*30)
print()


# 문자열 판단: isdigit(), isnumeric(), isdecimal(), isalpha(), isalnum(), islower(), isupper(),
#             isspace(), istitle(), isidentifier()
print('# 문자열 판단')
print('1234'.isdigit())    # => True
print('1234\u2155\u2156', '1234\u2155\u2156'.isnumeric())    # => 1234⅕⅖ True
print('123\u0663', '123\u0663'.isdecimal())    # => 123٣ True 
print('123\u0663', '123\u0663'.isnumeric())    # => 123٣ True 
print('abc한글'.isalpha())    # => True
print('123abc한글'.isalpha())    # => False
print('abc'.islower())    # => True
print('abc'.isupper())    # => False
print('abc'.isspace())    # => False
print('  \t \r\n'.isspace())    # => True
print('True is'.isidentifier())    # => False
print('False'.isidentifier())    # => True


# 문제.
# 다음의 문장에서 like가 있는 인덱스를 모두 찾아 출력하기
text = 'I like programming, I like swimming, I like 사과~~~~ I like kiwi!'
like_count = text.count('like') # 4

idx = text.find('like')
while idx != -1:
    print(idx, end=' ')
    idx = text.find('like' ,idx + 1)
