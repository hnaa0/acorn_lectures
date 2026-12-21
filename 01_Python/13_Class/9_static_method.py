# 인스턴스 메서드(instance method)
'''
- 가장 기본이 되는 클래스의 인스턴스가 가지고 있는 메서드
- 첫번째 매개변수는 self로 지정
'''

# 정적 메서드(static method)
'''
- 데코레이터 @staticmethod를 이용하여 정의
- self 인자 필요없는 메서드
- 인스턴스의 속성에 접근 불가
- 주로 유틸리티성 함수를 위한 용도로 사용
- 클래스의 어떤 속성도 변화를 일으키지 않는 함수 => 순수 함수
- 클래스 내부에 위치: 클래스와 연관이 높은 함수를 정의하고 싶을 때
- 클래스명.정적메서드()로 사용
'''

class Car:
    count = 0    # 클래스 변수

    def __init__(self, color='white', speed=0):
        self.color = color
        self.speed = speed
        Car.count += 1
        if not Car.is_valid_speed(speed):
            # 오류 발생: 적정 속도 범위가 아닌 경우
            raise ValueError('속도는 0 이상 300 이하여야 합니다')

    def __str__(self):
        return f'색상: {self.color}, 속도: {self.speed}'

    # 인스턴스 메서드
    def drive(self, speed):
        self.speed = speed
        print(f'현재 {self.speed}속도로 주행중입니다.')

    # 클래스 메서드
    @classmethod
    def print_count(cls):
        print(f'현재 {cls.count}번 째 자동차가 생산되었습니다.')

    # 팩토리 메서드
    @classmethod
    def create(cls):
        return cls()    # 인스턴스 생성

    # 정적 메서드
    # 속도가 허용 범위에 있는지 검사하는 기능
    # : 잘못된 속도를 입력하여 인스턴스 생성 시 오류 발생하기 위한 목적
    @staticmethod
    def is_valid_speed(speed:int) -> bool:
        return 0 <= speed <= 300

    # 연비를 이용해 주행거리 계산
    @staticmethod
    def cal_driving_distance(fuel, fuel_eff):
        '''
        연비를 이용해 주행거리 계산
        Args:
            fuel:
            fuel_eff:
        '''
        return fuel * fuel_eff


car1 = Car('red', 100)
print(car1)

# car2 = Car('red', 1000)
# print(car2)

distance = Car.cal_driving_distance(fuel=40, fuel_eff=15.2)
print('주행거리: ', distance)
