# 패키지(package)
'''
- 모듈들을 모아놓은 디렉토리
- 파이썬 모듈은 계층적으로 관리
- 일반 디렉터리와 다름
    - 내부에 __init__.py (빈 파일)파일이 존재

- 패키지 사용 방법
    import 패키지명.모듈
    import 패키지명.모듈 as 별칭
    from 패키지명 모듈 import 함수명
    from 패키지명 모듈 import *

tensorflow.keras.layers.input
'''
# mypack 디렉터리 안에 pack1 pack2 pack3 디렉토리 생성 후
# 각 디렉터리에 모듈파일 작성
# __init__.py는 3.3이후 버전에는 없어도 무방
'''
mypack/
├── pack1/
│   ├── __init__.py
│   ├── module11.py
│   └── module12.py
├── pack2/
│   ├── __init__.py
│   └── module21.py
└── pack3/
    ├── __init__.py
    └── module31.py
'''

# 패키지의 모듈 이용하기
# import mypack.pack1.module11
# mypack.pack1.module11.func1()

import mypack.pack1.module11 as m1
m1.func1()

from mypack.pack2.module21 import *
func3()

from mypack.pack2 import module21
module21.func4()

from mypack.pack3.module31 import func6
func6()


# 모듈 검색 경로
'''
- 패키지 이용 시 파이썬은 다음의 3가지 장소를 순서대로 돌며 해당 패키지를 찾음
    sys.modules: 모듈이나 패키지를 찾기 위해 가장 먼저 둘러보는 곳
                 import된 모듈과 패키지를 딕셔너리 형태로 저장하고 있음

    built-in-modules: 파이썬에서 제공하는 공식 라이브러리

    sys.path: 파이썬 라이브러리들이 설치된 경로
              리스트로 구성
'''

import sys

print('-- <<path>> '.ljust(40, '-'))
print(sys.path)
print('-- <<builtin_module_names>> '.ljust(40, '-'))
print(sys.builtin_module_names)
print('-- <<modules>> '.ljust(40, '-'))
print(sys.modules)


# 실무에서 사용(작성)되는 패키지 사례
'''
ml_project/
├── main.py
└── mlutils/
    ├── __init__.py
    ├── data_loader.py
    ├── preprocessing.py
    ├── metrics.py
    └── model_utils.py
'''