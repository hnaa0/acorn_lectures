class Car:
    def __init__(self, modelNum:str, color:str='white', model:str='acorn', speed:int=0):
        '''
        인스턴스 생성, modelNum은 사용자가 입력하여 생성
        Args:
            필드 기본값
            color -> 'white'
            model -> 'acorn'
            speed -> 0
            modelNum -> 사용자가 객체 생성시 입력
        '''
        self.__modelNum = modelNum
        self.color = color
        self.__model = model
        self.speed = speed
        print(f'Car 인스턴스 {self.__modelNum} 생성')

    def getModelNum(self):
        return self.__modelNum

    def getColor(self):
        return self.color

    def getModel(self):
        return self.__model

    def getSpeed(self):
        return self.speed
    
    def setModelNum(self, modelNum):
        self.__modelNum = modelNum

    def setColor(self, color):
        self.color = color

    def setModel(self, model):
        self.__model = model

    def setSpeed(self, speed):
        self.speed = speed

    def upSpeed(self, value):
        '''
        현재 속도에 증가속도를 더해서 속도를 올리는 메서드
        주행 속도가 100 넘으면 메시지 출력(과속)
        '''
        self.speed += value
        print(f'현재속도는 {self.getSpeed()}')
        if self.speed >= 100:
            print('과속입니다. 속도를 줄이세요')

    def downSpeed(self, value):
        '''
        현재 속도에 감소속도를 빼서 속도를 내리는 메서드
        '''
        down_value = self.speed - value
        if down_value > 0:
            print(f'현재속도는 {self.getSpeed()}')
            self.speed = down_value
        else:
            self.speed = 0
            print('정지하였습니다')

    def stop(self):
        '''
        속도를 0으로 변경해 정지하는 메서드
        '''
        self.speed = 0

    def drive(self, speed):
        self.speed = speed
        print(f'현재 {self.speed}속도로 주행중입니다.')

    def __repr__(self):
        '''
        인스턴스 정보 문자열 반환
        '''
        return f'모델넘버: {self.getModelNum()}\n모델명: {self.getModel()}\n색상: {self.getColor()}\n속도: {self.getSpeed()}'


if __name__ == '__main__':
    car = Car('123')
    print(car)
    for i in range(1, 12):
        speed = i * 2
        car.upSpeed(speed)