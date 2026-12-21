#  비공개필드/메서드
'''
- 비공개 필드: 필드를 클래스 내부에서만 사용가능
    사용형식: __필드명

- 비공개 메서드: 클래스 내부에서만 사용가능한 메서드
    클래스 내부의 다른 메서드가 호출해서 사용
    사용형식: __메서드명()
'''

class Car:
    def __init__(self, modelN, color:str='white', speed:int=0, model:str='acorn'):
        self.modelN = modelN
        self.__color = color
        self.speed = speed
        self.__model = model    # 비공개필드

    def __modelN(self):
        return self.modelN

    def getModel(self):
        return self.__model

    def getColor(self):
        return self.__color

    def setModel(self, model):
        self.__model = model

    def setColor(self, color):
        self.__color = color

    def printInfo(self):
        print('색상', self.getColor())
        print('모델', self.getModel())
        print('모델넘버', self.__modelN())

car = Car('111')
# print(car.model)
# AttributeError: 'Car' object has no attribute 'model'

print(car.getColor())
print(car.getModel())
car.setColor('orange')
print(car.getColor())

car2 = Car('123')
# print(car2.__modelN())
car2.printInfo()