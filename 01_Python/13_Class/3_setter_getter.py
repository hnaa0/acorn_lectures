# 필드의 값 반환 및 변경 메서드
#   : 객체의 필드를 직접 접근하여 변경하지 않고 메서드를 사용하여 접근

class Car:
    def __init__(self, color:str='white', speed:int=0, model:str='acorn'):
        self.color = color
        self.speed = speed
        self.model = model

    # 필드 값 반환 메서드: getter
    def getColor(self):
        return self.color

    def getModel(self):
        return self.model

    def getSpeed(self):
        return self.speed

    # 필드 값 변경 메서드: setter
    def setColor(self, color):
        self.color = color

    def setModel(self, model):
        self.color = model

    def setSpeed(self, speed):
        self.color = speed

    def drive(self):
        self.speed = 50


car = Car()
print('자동차 색상', car.getColor())
print('자동차 모델', car.getModel())
car.setColor('pink')
print('자동차 색상', car.getColor())