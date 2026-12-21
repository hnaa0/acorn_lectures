# 파일 쓰기(출력)
'''
write(문자열): 문자열을 파일에 쓰기
writelines(리스트): 리스트를 파일에 쓰기, 줄바꾸기가 자동으로 삽입되지 않음
'''

music = '''기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
쫓아내지 말고 품어주어라
아주 예쁜 돌이 된단다

햇빛 뒤에 그늘이 있는 건
사랑스러운 모습이야
밝은 미소를 짓지 않아도
사랑할 이유가 많단다

너의 웃음과 조화로운 너의 눈물

이보다 더 좋은 것은 없어
흐린 날도 화창한 날도 시린 날도
끼우고 나면 다 퍼즐이 될 거야

기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
겁내지 말고 마주앉아라
찬란한 그림이 된단다

너의 웃음과 조화로운 너의 눈물
이보다 더 좋은 것은 없어
흐린 날도 화창한 날도 시린 날도
끼우고 나면 다 퍼즐이 될 거야

이보다 더 좋은 게 어딨어
슬프고도 외로운 밤이
찾아오지 않는 날
모든 게 애틋할 거야

너의 웃음과 조화로운 너의 눈물

기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
'''

f2 = open('12_FileIO/music.txt', 'w', encoding='utf-8')
f2.write(music)
f2.close()

f = open('12_FileIO/music.txt', 'r', encoding='utf-8')
print(f.read())
f.close()


# 문제.
# 키보드로부터 입력받은 문자열을 'keyString.txt' 파일로 쓰고, 저장된 파일을 읽어 출력하기

# file_name = '12_FileIO/keyString.txt'
# string = input('입력하세요: ')

# file = open(file_name, 'w', encoding='utf-8')
# file.write(string)
# file.close()
# print('읽기'.center(20, '-'))
# file = open(file_name, 'r', encoding='utf-8')
# print(file.read())
# file.close()


# 문제. 
# 5명 학생의 이름과 성적을 키보드로부터 입력받아 파일(score.txt)로 저장
'''
[파일 내용]
id, name, score
1, 홍길동, 100
2, 이순신, 60
3, 강감찬, 80
4, 최영, 90
5, 방자, 80
'''
# file_name = '12_FileIO/score.txt'

# file = open(file_name, 'w', encoding='utf-8')
# file.write('id, name, score \n')

# for i in range(5):
#     name = input('이름: ')
#     score = input('점수: ')
#     file.write(str(i+1)+',')
#     file.write(name + ',')
#     file.write(score + '\n')
# file.close()

# file = open(file_name, 'r', encoding='utf-8')
# print(file.read())
# file.close()

# file = open(file_name, 'r', encoding='utf-8')
# print(file.readlines())
# file.close()

data = ['id, name, score\n', 
 '1,고양이,55\n', '2,강아지,22\n', 
 '3,햄스터,55\n', '4,다람쥐,33\n', '5,공룡,66\n']

fname = '12_FileIO/score2.txt'
f = open(fname, 'w', encoding='utf-8')
f.writelines(data)
f.close()


# 파일쓰기모드 'a'
fname = '12_FileIO/score3.txt'
f = open(fname, 'w')
f.write('hello')
f.close()

f = open(fname, 'a')
f.write('hahahhahahahah')
f.close()

f = open(fname, 'r')
print(f.read())
f.close()