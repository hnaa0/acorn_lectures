'''
show_name() 함수
- 이름을 키보드로 입력받고 출력하는 함수

show_phone() 함수
- 연락처를 키보드로 입력받고 출력하는 함수

[실행결과]
이름입력: 홍길동
연락처입력: 010-111-1111
홍길동
010-111-1111
-------------------------
input_name() 함수
- 키보드로 입력받은 이름 저장

get_name() 함수
- 저장된 이름 출력
- 저장된 이름이 없으면(빈문자열) '이름없음' 출력

main() 함수
- 이름 입력 input_name() 함수와 이름 출력 get_name() 함수를 차례로 수행

info 모듈을 실행할 때 main() 함수가 실행되고 
다른 모듈에서 info 모듈을 임포트할 때는 main()이 실행되지 않도록 코드 추가
'''
name = ''
def input_name():
    global name    
    # 밖에서 전역변수 선언하지 않아도 global 키워드를 붙이면 전역변수로 네임스페이스 생성됨
    # 그치만 이렇게 하는 경우 위치에 따라 생성 시기가 달라지기 때문에 주의
    name = input('이름 입력: ')

def get_name():
    print('이름없음' if name == '' else name + '입니다')

def show_name():
    input_name()
    get_name()

def show_phone():
    phone = input('연락처 입력: ')
    print(phone)

def main():
    input_name()
    get_name()

if __name__ == '__main__':
    main()