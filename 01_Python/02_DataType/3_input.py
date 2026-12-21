# input() 함수 : 표준 입력 장치(키보드)로부터 입력을 받는 함수(내장함수)
#                변수 = input('프롬프트 문자열')
#                입력값은 문자열로 저장됨
# name = input('이름은 ')
# age = input('나이는 ')
# print(name, age)
# print(type(name), type(age))


# 연습문제1.
# 두 정수를 입력받고 합계 출력하기
num1 = int(input('num1: '))
num2 = int(input('num2: '))
print(f'num1 + num2 = {num1 + num2}')


# 연습문제2.
# 3과목의 점수를 입력받아 총점과 평균 계산하여 출력하기
# 실행 결과 예.
'''
국어 점수 : 90
영어 점수 : 80
수학 점수 : 80
총점 : 250
평균 : 83.33
'''
korScore = int(input('국어 점수: '))
engScore = int(input('영어 점수: '))
mathScore = int(input('수학 점수: '))
totalScore = korScore + engScore + mathScore
avgScore = totalScore / 3
print(f'총점: {totalScore}\n평균: {avgScore:.2f}')



# 연습문제3.
# 몸무게와 키를 입력받아서 BMI 지수 계산하여 출력하기
# BMI 지수 계산식: 몸무게 / 키 ** 2 (키는 m단위)
# 실행 결과 예.
'''
몸무게(kg) : 73.5
키(cm) : 170.0
당신의 BMI는? 25.43
'''
# 참고. 대한비만학회 기준 BMI 분류
'''
저체중: 18.5 미만
정상: 18.5 ~ 22.9
과체중: 23 ~ 24.9
비만: 25.0 이상
고도비만: 30.0 이상
'''
weight = float(input('몸무게(kg): '))
height = float(input('키(cm): '))
bmi = weight / (height / 100) ** 2
print(f'당신의 BMI는? {bmi:.2f}')
