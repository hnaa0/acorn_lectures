# [문자열 연습문제]

# 1-1.

# 1-2.

# 1-3.

# 1-4.


# 2.
# 코드 의미 설명
print('{0:>10s}'.format('python'))
# python이라는 문자열을 전체 10자리 중에 오른쪽으로 정렬해서 출력


# 3.
# 출력 결과와 같이 나오도록 빈칸에 코드 완성
'''
[출력결과]
This Is PYTHON
'''
print('3번'.center(20, '-'))

str1 = 'this is'
str2 = 'PythON'

print(str1.title() + ' ' + str2.upper())


# 4.
# 문자열을 입력받은 후 문자 o는 $로 변경하여 출력하는 코드를 작성하시오.
'''
[입력]
문자열을 입력하세요: I like cooking!

[출력결과]
I like c$$king!5050/
'''
print('4번'.center(20, '-'))

# txt = input('문자열을 입력하세요: ')
# print(txt.replace('o', '$'))


# 5.
# 연/월/일 형식으로 문자열을 입력받아 10년 후 날짜를 예시와 같이 출력
'''
[입력]
날짜(연/월/일) 입력: 2022/01/01

[출력결과]
입력한 날짜의 10년 후 => 2032년1월1일
'''
print('5번'.center(20, '-'))

txt = input('날짜(연/월/일) 입력: ')
txt_split = txt.split('/')
year = int(txt_split[0])
month = int(txt_split[1])
day = int(txt_split[2])

print(f'입력한 날짜의 10년 후 => {year + 10}년{month}월{day}일')



# 6.
# 입력한 숫자만큼 하트 문자를 출력
print('6번'.center(20, '-'))

HEART_UNICODE = '\u2665'

num = input('숫자를 여러 개 입력하세요: ')

for i in num:
    if i != '0':
        print(HEART_UNICODE * int(i))

