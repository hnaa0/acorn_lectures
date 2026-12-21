# 클래스 메서드(class method)
'''
- 인스턴스를 통하지 않고 클래스에서 바로 호출해서 사용
- 메서드 윗줄에 @classmethod를 붙여서 구분
- 메서드의 첫번째 매개변수로 cls 키워드를 지정
- 메서드 내에서 클래스 변수. 클래스 메서드를 접근할 때 사용
- 목적: 팩토리 메서드(객체 생성)를 작성하거나, 클래스 속성(변수)에 접근하기 위해 사용
- 클래스 자체가 넘어 옴

- 형식
    @classmethod
    def 클래스메서드이름(cls, *매개변수):
        코드들

- 호출
    클래스명.클래스메서드이름()
'''

class Car:
    count = 0    # 클래스 변수

    def __init__(self, color='white', speed=0):
        self.color = color
        self.speed = speed
        Car.count += 1

    def __str__(self):
        return f'색상: {self.color}, 속도: {self.speed}'

    @classmethod
    def print_count(cls):
        print(f'현재 {cls.count}번 째 자동차가 생산되었습니다.')

    # 팩토리 메서드
    @classmethod
    def create(cls):
        return cls()    # 인스턴스 생성

        


car1 = Car('red')
car2 = Car('blue')
Car.print_count()
car3 = Car.create()
Car.print_count()
print(car1)
print(car2)
print(car3)