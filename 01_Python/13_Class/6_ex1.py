# 실습문제1.
# 다음의 조건에 맞는 자동차 클래스를 정의하고 사용하기
'''
클래스명: Car
필드: 
    color: str
    model: str -> 비공개 필드
    speed: int
    modelNum: str -> 비공개 필드

    인스턴스 생성시 필드 기본값 지정
    color -> 'white'
    model -> 'acorn'
    speed -> 0
    modelNum -> 사용자가 객체 생성시 입력

메서드:
    - 각 필드 값 반환, 변경 메서드 정의
    - upSpeed(증가속도): 현재 속도에 증가속도를 더해서 속도를 올리는 메서드
            주행속도가 100 넘으면 메시지 출력(과속)
    - downSpeed(감소속도): 현재 속도에 감소속도를 빼서 속도를 내리는 메서드
    - __repr__() 메서드: 인스턴스 정보 문자열 반환
    - stop(): 속도를 0으로 변경하며 정지하는 메서드
'''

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
        self.speed = 0

    def __repr__(self):
        '''
        인스턴스 정보 문자열 반환
        '''
        return f'모델넘버: {self.getModelNum()}\n모델명: {self.getModel()}\n색상: {self.getColor()}\n속도: {self.getSpeed()}'


car = Car(input('모델넘버: '))
print(car)
car.upSpeed(180)


# 실습문제2.
# dog 클래스
'''
- 필드: 
    breed: 품종 str -> 비공개필드
    age: 나이 int
    color: 털색 str
    size: 크기 str
    name: 이름 str

- 메서드:
    앉다: sit()
    서다: stand()
    자다: sleep()
    먹다: eat()
    놀다: play()
    뛰다: run()

- 인스턴스 생성 시 
    품종과 이름은 사용자가 입력하도록 함
    dog(이름) 생성되었다는 문자열 출력
- 인스턴스 삭제 시 
    품종과 이름의 dog 삭제되었다는 문자열 출력

-print(인스턴스명) 사용하면 dog 인스턴스 정보 출력
'''


class Dog():
    def __init__(self, name:str='백구', breed:str='진도', age:int=1, color:str='white', size:str='중형견'):
        self.name = name
        self.__breed = breed
        self.age = age
        self.color = color
        self.size = size
        print(f'{self.name}이(가) 생성되었어요!')

    def __del__(self):
        print(f'{self.getName()}이(가) 삭제되었어요')

    def getName(self):
        return self.name
    
    def getBreed(self):
        return self.__breed
    
    def getAge(self):
        return self.age
    
    def getColor(self):
        return self.color
    
    def getSize(self):
        return self.size

    def setName(self, name):
        self.name = name
    
    def setBreed(self, breed):
        self.__breed = breed
    
    def setAge(self, age):
        self.age = age
    
    def setColor(self, color):
        self.color = color
    
    def setSize(self, size):
        self.size = size

    def sit(self):
        print(f'{self.name}이(가) 앉았어요')
    
    def stand(self):
        print(f'{self.name}이(가) 일어섰어요')
    
    def run(self):
        print(f'{self.name}는 달리는 중')
    
    def sleep(self):
        print(f'{self.name}는 자는 중')
    
    def eat(self, food:str):
        print(f'{self.name}는 {food} 먹는 중')
    
    def play(self, play:str):
        print(f'{self.name}는 {play} 중')
    
    def __repr__(self):
        return f'이름: {self.getName()}\n품종: {self.getBreed()}\n나이: {self.getAge()}\n색상: {self.getColor()}\n크기: {self.getSize()}'

name = input('강아지 이름: ')
breed = input('강아지 품종: ')

dog = Dog(name=name, breed=breed)
print(dog)

dog.eat('간식')
dog.play('공놀이')