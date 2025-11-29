# 1.
def factorial(k):
    result = 1  # 결과를 1로 초기화
    for i in range(1, k + 1):  # 1부터 n까지 반복
        result *= i  # 각 숫자를 곱함
    return result


# 2.
def euler(n):
    result2 = 0
    for i in range(n):
        result2 += 1 / factorial(i)
    print("euler({0:2}) = {1:3.5f}".format(n, result2))

# 3.

n = int(input("n을 입력하시오: "))
euler(n)