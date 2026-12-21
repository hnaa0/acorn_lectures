# 여러줄 문자열
multiline = '''
사과
배
바나나
'''
print(multiline)
long_str = '한줄 문자열인데 한 줄에 표현하기에 너무 긴 경우 \
줄의 마지막에 백슬래시를 사용하면 여러 줄로 입력하지만 한 줄 문자열이 됨'
print(long_str)


# 문자열 서식 지정(format)
# 방법1. 포맷코드 사용: %s, %d, %f, %c, ...
name = 'hong'
addr = 'seoul'
avg = 86.5
total = 350
result = '이름: %s, 주소: %s, 총점: %d, 평균: %.1f' % (name, addr, total, avg)
print(result)


# 방법2. format() 함수 사용
result = '이름: ' + format(name, 's') + ', 총점: ' + format(total, 'd')
print(result)


# 방법3. '문자열 {위치인덱스}'.format(변수)
#        '문자열 {변수}'.format(변수 = 값)
#        '문자열 {위치인덱스:포맷코드}'.format(변수)
result = '이름: ' + format(name, 's') + ', 총점: ' + format(total, 'd')
print(result)
result = '이름: {0}, 주소: {1}, 총점: {2}, 평균: {3}'.format(name, addr, total, avg)
print(result)
result = '이름: {name}, 나이: {age}'.format(name='mimi', age=50)
print(result)


# 방법4. f-string
#       f'문자열 {변수:포맷서식} 문자열'
pi = 3.141592
result = '원주율은 {0:.2f}'.format(pi)
print(result)
result = '원주율은 {0:10.2f}'.format(pi)
print(result)


# 정렬문자를 사용: >, <, ^
print('-' * 20)
text = '파이썬'
print('{}'.format(text))
print('{0}'.format(text))
print('{0:<10}'.format(text))   #전체 10자리, 왼쪽 정렬
print('{0:>10}'.format(text))   #전체 10자리, 오른쪽 정렬
print('{0:^10}'.format(text))   #전체 10자리, 가운데 정렬
print('{0:-^10}'.format(text))   #공백문자 지정

print('-' * 20)

n = 3
tea = '녹차'
result = f'댕댕이는 {tea}를 하루에 {n}번 마십니다'
