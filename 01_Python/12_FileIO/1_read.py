# 파일입출력
'''
파일입출력 단계
1단계: 파일열기
        파일객체변수 = open(파일경로, 파일모드)
        파일경로: 문자열 형식으로 파일의 경로를 지정
            ex. 'data.txt' (상대경로)
                'C:/data/test.txt' (절대경로)
        파일모드: r 읽기 / w 쓰기 / a 뒤에붙여쓰기  |   + => 읽기/쓰기 가능
                텍스트파일  r / w / a           r+ / w+ / a+
                이진파일   rb / wb / ab         rb+ / wb+ / ab+
                
2단계: 파일처리
        파일객체변수.read()        
        파일객체변수.readline()        
        파일객체변수.readlines()        
        파일객체변수.write()        
        파일객체변수.writelines()        
3단계: 파일닫기

'''

# 파일읽기
f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
# data.txt 파일은 한글문자가 utf-8 문자코드로 저장되어 있음
text = f.read()    # text: 문자열
print(text)
f.close()

f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
# data.txt 파일은 한글문자가 utf-8 문자코드로 저장되어 있음
text = f.readlines()    # text: 리스트 (한 줄 단위 문자열들의 리스트)
print(text)
f.close()

f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
# data.txt 파일은 한글문자가 utf-8 문자코드로 저장되어 있음
text = f.readline()    # text: 한 줄 문자열
print(text)
f.close()

f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
# data.txt 파일은 한글문자가 utf-8 문자코드로 저장되어 있음
while 1:
    line = f.readline()
    if not line:
        break
    print(line)
f.close()

f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
# data.txt 파일은 한글문자가 utf-8 문자코드로 저장되어 있음
for line in f.readlines():
    print(line.strip())
f.close()

# seek() 메서드: 파일 포인터의 위치를 원하는 위치로 이동시키는 메서드
#   - 파일은 내부적으로 파일포인터가 존재
#   - 파일포인터는 현재 읽거나 쓸 위치를 가리킴
#   - seek(offset, whence)
#           offset: 이동할 바이트 수
#           whence: 기준 위치(생략 가능)
#                   0: 파일의 시작(기본값) 
#                   1: 현재 위치 
#                   2: 파일의 끝

print('-' * 20)
f = open('12_FileIO/data.txt', 'r', encoding='utf-8')
print(f.read())
print('#' * 10)
f.seek(6)    # 한글 1문자: utf-8은 3바이트, utf-16은 2바이트
print(f.read(10))