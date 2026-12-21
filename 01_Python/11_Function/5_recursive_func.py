# 재귀함수(recursive function)
'''
- 자신을 함수 내부에서 호출하는 함수
'''

def self_call():
    print('하', end='')
    self_call()

# self_call()
# 자신을 되부르는 호출 시 무한 호출이 발생하면 스택오버플로우(stack overflow)가 됨
# 반드시 무한호출이 되지 않도록 호출이 반환되는(중단되는) 코드를 넣어줘야 함

def self_call2(n):
    if n == 0:
        return 0
    else:
        print('하', end='')
        self_call2(n - 1)

self_call2(10)

print()
# 문제1.
# 정수 1부터 n까지 더한 결과를 반환하는 함수
def add(n):
    result = 0
    for i in range(1, n+1):
        result += i

    return result

answer = add(3)
print('문제1', answer)



# 문제2.
# 정수 1부터 n까지 더하는 재귀함수

'''
def add_recur(n):
    if n == 1:
        return 1
    return n + add_recur(n-1)

n = 10
print(f'1부터 {n}까지의 합은 {add_recur(n)}')
'''

def add_recur(n):
    if n == 1:
        return 1
    return n + add_recur(n-1)
    
answer = add_recur(3)
print('문제2', answer)


# 문제3.
# n번째 피보나치 수열 생성하는 함수
# => 메모리 낭비를 가져오는 재귀 구조

def fibo(n):
    if n <= 1:
        return n
    return fibo(n-2) + fibo(n-1)
    
# print(fibo(5))
