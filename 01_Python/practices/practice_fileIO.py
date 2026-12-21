# 1. 
# 파일 s.txt에 있는 내용을 읽고 결과와 같이 줄단위 기준으로 정렬한 후 그 결과를 출력하는 프로그램 작성
'''
[출력결과]
cat dog
dog pig
ham bird
pig ham
'''
# fname = 'practices/s.txt'

# with open(fname, 'r', encoding='utf-8') as f:
#     lines = f.readlines()
#     print(lines)

# for line in sorted(lines):
#     line = line.replace('\n','')
#     print(line)

# 2.
# Yesterday 가사가 저장되어 있는 텍스트 파일을 읽어 가사에 사용되고 있는 단어들의 목록을 알파벳 순서로 출력하고,
# 각 단어들이 몇 개씩 사용되고 있는지 단어별 개수를 출력하는 프로그램 작성
#   - 리스트, 세트, 딕셔너리 등의 자료구조를 이용
#   - 단어들은 모두 소문자로 변환하여 사용한다.

# fname = 'practices/yesterday.txt'
# with open(fname, 'r', encoding='utf-8') as f:
#     lines = f.readlines()

# word_dict = {}

# for line in lines:
#     line = line.lower()
#     line = line.replace(',','')
#     line = line.replace('\n','')

#     word_split = line.split(' ')

#     for word in word_split:
#         if word in word_dict:
#             word_dict[word] += 1
#         else:
#             word_dict[word] = 1

# print('yesterday.txt 단어별 빈도'.ljust(30, '-'))
# for word in sorted(word_dict):
#     print(f'{word}: {word_dict[word]}')


# 3.
# 회원명단을 입력받아 저장하거나, 회원명단파일을 열어 저장되어 있는 회원 명단을 출력하는 프로그램 작성
#   - 회원명단을 입력받아 파일로 저장하는 함수 작성
'''
input_member(input_file명)
    - 함수의 매개변수는 명단을 저장할 파일명
    - 사용자로부터 명단을 입력받고 저장이 완료된 후 '저장되었습니다'를 출력
    - 명단입력은 q키를 누를 때까지 계속 작업
'''

#   - 사용자가 입력한 파일을 열어서 출력해주는 함수 작성
'''
output_member(output_file명) 
    - 함수의 매개변수는 회원명단이 있는 파일명
    - 전달된 파일명을 이용하여 파일에 들어있는 데이터를 출력
'''

# 메인에서는 실행결과와 같이 선택한 작업에 해당하는 함수를 호출하여 수행
'''
- q를 입력할 때까지 실행은 무한 반복
- 사용자에게 '저장 1, 출력 2, 종료 q' 중에서 선택하게 함
- 전달된 파일명을 이용하여 파일에 들어있는 데이터를 출력
'''

'''
[출력결과]
저장 1. 출력 2. 종료 q : 1
멤버 명단을 저장할 파일명을 입력하세요: mem.txt
멤버를 입력하세요(종료는 q): 강감찬
멤버를 입력하세요(종료는 q): 이순신
멤버를 입력하세요(종료는 q): 성춘향
멤버를 입력하세요(종료는 q): q
저장 1. 출력 2. 종료 q: 2
멤버 명단이 저장된 파일명을 입력하세요: mem.txt
강감찬
이순신
성춘향
저장 1. 출력 2. 종료 q: q
'''