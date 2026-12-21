# with문
'''
- 파일이나 네트워크와 같은 자원을 사용한 뒤 자동으로 정리해주는 문장
- 파일 입출력에서 with문
    with open('파일명', '모드', encoding=인코딩) as 파일객체:
        실행문
    -파일객체.close() 문장을 쓰지 않아도 파일처리가 끝나면 자동으로 close됨
'''

data = ['id, name, score\n', 
 '1,고양이,85\n', '2,강아지,25\n', 
 '3,햄스터,55\n', '4,다람쥐,35\n', '5,공룡,70\n']

fname = '12_FileIO/score2.txt'

with open(fname, 'w', encoding='utf-8') as f:
    f.writelines(data)

with open(fname, 'r', encoding='utf-8') as f:
    print(f.read())


# 문제.
# '12_FileIO/score2.txt' 파일의 데이터를 읽어 
# score가 높은 순위로 데이터를 정렬 데이터 파일 result.csv 생성하기
'''
[result.csv]
id, name, score, rank
1,고양이,85,1
2,강아지,25,5 
3,햄스터,55,3
4,다람쥐,35,4
5,공룡,70,2
'''
