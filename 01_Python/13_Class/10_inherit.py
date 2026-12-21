# 클래스의 상속
'''
- 기존의 클래스의 속성과 메서드를 물려받아 사용
- 파이썬의 모든 클래스는 object 클래스에서 상속받아 정의됨
- 상속의 목적
    - 코드의 재사용

- Super(base/부모)클래스 vs Sub(derived/자식)클래스

- 상속 구현 문법

class 클래스명(상속클래스명):
    클래스변수
    
    def 메서드(self, ...):
        수행코드
'''

from car import Car

class Truck(Car):
    def __init__(self, modelNum, color = 'white', model = 'acorn', speed = 0, load:float=1):
        super().__init__(modelNum, color, model, speed)
        self.load = load

    # 슈퍼클래스에 있던 메서드를 다시 정의(재정의:overriding)
    def drive(self):
        print(f'현재 {self.speed}속도로 {self.load}톤의 짐을 싣고 주행중입니다.')

    def loading(self):
        print(f'최대 {self.load}톤의 짐을 운반할 수 있는 트럭.')

truck = Truck(modelNum='3335', load=0.5)
print(truck)
truck.loading()