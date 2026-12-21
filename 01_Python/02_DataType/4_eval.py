# eval() 함수

x = eval(input('숫자1 입력: '))
y = eval(input('숫자2 입력: '))
text = '3 + 10'
print(f'{x} + {y} = {x + y}')
print(f'{text} => {eval(text)}')