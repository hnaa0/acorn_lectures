# csv 파일 읽고 쓰기
'''
- csv 모듈을 이용하여 csv 파일을 읽고 쓰기
    import csv

- csv 파일
    : Comma Separate Values 파일

- csv 파일읽기: csv.reader(파일객체)
- csv 파일쓰기: csv.writer(파일객체)
'''
import csv

# csv 파일 쓰기
with open('12_FileIO/student.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['이름', '국어', '영어', '수학'])
    writer.writerow(['고양이', 90, 80, 88])
    writer.writerow(['강아지', 80, 98, 85])

# csv 파일 읽기
with open('12_FileIO/student.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)    # 첫줄을 건너뜀
    for row in reader:
        print(row)

data2 = [
    ['이름', '국어', '영어', '수학'],
    ['고양이', '90', '80', '88'],
    ['강아지', '80', '98', '85'],
    ]

# csv 파일 쓰기
with open('12_FileIO/student2.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(data2)

# csv를 딕셔너리 형태로 읽기
with open('12_FileIO/student.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)

    for row in reader:
        print(row)