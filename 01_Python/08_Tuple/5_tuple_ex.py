# 2차원 튜플

tt = ((1, 2, 3), (4, 5, 6), (7, 8, 9))

print(tt)

# 2차원 튜플의 요소 접근
# 0행 2열의 요소
print(tt[0][1])

# [문제1]
# 튜플의 모든 요소 출력하기
'''
[출력결과]
1 2 3
4 5 6
7 8 9
'''

for x in range(len(tt)):
    item = tt[x]
    for y in item:
        print(y, end=' ')
    print()

'''
for t_r in tt:
    for t in t_r:
        print(t, end=' ')
    print()
'''


# [문제2]
# 튜플에 데이터 40을 추가할 수 있는 방법은?
'''
print(tt)
(10, 20, 30, 40)
'''
tt = (10, 20, 30)

tt_1 = (40,)
tt = tt + tt_1
print(tt)

'''
tt = (10, 20, 30)
t2 = tuple([40])
tt = tt + t2
print(tt)


tt = (10, 20, 30)
tt = list(tt)
tt.append(40)
tt = tuple(tt)
print(tt)
'''



'''
[튜플의 실무 활용 예]
    1. 변경되면 안되는 데이터 저장: 안정성 보장
        : gps 좌표, rgb 색상정보 등
    
    2. 여러 값을 한 번에 변환
        : 함수의 반환값
    
    3. 딕셔너리의 키 값으로 사용
        : immutable
        ex. { (120, 80): 'Tank', }

    4. 데이터베이스 조회 결과
        : 한 행(row) 표현
    
    5. 여러 변수 동시 할당(언패킹)
        : 코드 간결하게 표현

    6. ai/데이터 분석
        : shape, size 정보
'''