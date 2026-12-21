# 모듈(module)
'''
- 모듈이란?
    함수, 변수, 클래스들을 모아놓은 파일(.py)
    서로 연관된 작업을 하는 코드들의 모임

- 함수: 특정한 기능을 수행하는 코드의 집합
- 모듈: 함수, 클래스들을 모아놓은 파일
- 패키지(package): 여러 모듈을 모아놓은 디렉토리

- 모듈을 사용하는 이유
    - 코드의 재사용(경제적): 자주 사용되는 함수를 한 번 작성해놓고 여러 곳에서 import해서 사용
    - 코드 작성과 관리가 쉬워지고 효율적: 코드를 기능에 따라 모듈 단위로 분리하여 설계함으로써 
                                     효율적인 개발과 유지보수 가능
    - 독립적인 네임스페이스(이름공간): 모듈마다 서로 다른영역이므로, 
                                  동일한 이름의 함수나 변수들을 각 모듈에서 사용 가능
    
- 모듈의 종류
    - 표쥰 모듈: 파이썬 언어 패키지 안에 기본적으로 포함되어 있는 모듈
                수백개 모듈이 존재
                    ex. ramdom, sys, os, pathlib, datetime, glob, statistics, collection,...
                    
    - 사용자 정의 모듈: 개발자가 직접 정의한 모듈

    - 써드파티(third party) 모듈: 협력업체나 개인이 만들어서 제공하는 모듈

- 모듈의 생성과 사용
    - 하나의 파일에 모든 코드를 넣지 말고
      함수, 변수, 클래스 단위로 별도의 파일을 만들어 놓고
      필요한 곳에서 import문으로 메모리에 불러들여 사용
'''

# 모듈의 생성: calculator.py

# 모듈 이용
import calulator

a, b = 10, 4
print(f'{a}+{b}={calulator.add(a, b)}')
print(f'{a}-{b}={calulator.sub(a, b)}')
print(f'{a}*{b}={calulator.mul(a, b)}')
print(f'{a}/{b}={calulator.div(a, b)}')

print('__name__: ', __name__)
print('calculator.__name__: ', calulator.__name__)

# 모듈 임포트 == 모듈 참조
'''
- 모듈 전체 참조: 
    import 모듈명
    import 모듈명 as 별칭

    ex. import pandas
        pandas.read_csv()
        
        => import pandas as pd
           pd.read_csv()
        
        import matplotlib.pyplot
        matplotlib.pyplot.plot()

        => import matplotlib.pyplot as plt
           plt.plot()

- 모듈 내 함수를 참조할 경우
    모듈명.함수명(클래스)

    ex. import pandas as pd
        pd.DataFrame()

        import math
        math.pow()

        import datetime
        datetime.now()

- 모듈 내에서 일부만 참조
    from 모듈명 import 변수명 or 함수명(클래스)
    from 모듈명 import 변수명 or 함수명(클래스) as 별칭

    ex. from datetime import date

    from 모듈명 import *
    -> *는 __로 시작하는 스페셜 변수나 매직메서드를 제외한 모든 것 참조
'''

# 문제.
# 이름과 연락처를 출력하는 show_name(), show_phone() 함수를 갖는 모듈 info.py를 작성하고,
# 모듈을 임포트하여 사용해보기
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

# import info

# # info.show_name()
# # info.show_phone()

# name_list = []
# for _ in range(5):
#     info.input_name()
#     name_list.append(info.name)
# print(name_list)


# 변수가 import 안되는 상황? 함수만 가능?
from info import *
''' 
=> * 에 해당하는 함수, 변수를 복사해두고 사용하게 되기 때문에
input_name으로 업데이트한 name이 반영이 안됨
필드, 변수를 사용할 때에는 명시적으로 import하는 것을 권장
'''

name_list = []
for _ in range(5):
    input_name()
    name_list.append(name)
print(name_list)
