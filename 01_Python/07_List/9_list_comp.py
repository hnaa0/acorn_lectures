# 리스트 컴프리헨션

num_list = []
for n in range(10):
    num_list.append(n)
print(num_list)

num_list = [n for n in range(10)]    # 리스트 컴프리헨션
print(num_list)


# 문제1.
# 1부터 10 사이의 두 정수들의 합의 결과를 리스트로 출력하기
result = set()
for x in range(1, 11):
    for y in range(1, 11):
        result.add(x + y)
print(list(result))

# 교수님코드
result = [num1 + num2 for num1 in range(1, 11) for num2 in range(1, 11)]
print(result)



# 문제2.
# 메인메뉴 1개와 사이드메뉴 1개의 조합을 모두 구하기
main = ['치킨', '피자', '볶음밥']
side = ['단무지', '피클', '김치']

answer = []
for m in main:
    for s in side:
        answer.append((m, s))
print(answer)

# 리스트 컴프리헨션
answer1 = [(m, s) for m in main for s in side]
print(answer1, type(answer1))

# 세트 컴프리헨션
answer2 = {(m, s) for m in main for s in side}
print(answer2, type(answer2))

# 딕셔너리 컴프리헨션
answer3 = {m:s for m in main for s in side}
print(answer3, type(answer3))