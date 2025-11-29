import math

# 모집단 표준편차 구하는 공식
def population_std(data):
    mean = sum(data) / len(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return math.sqrt(variance)

# 표본 표준편차 구하는 공식
def sample_std(data):
    mean = sum(data) / len(data)
    variance = sum((x - mean) ** 2 for x in data) / (len(data) - 1)
    return math.sqrt(variance)

# 소수점 n자리 반올림 함수
# 첫번째 인자는 값(3,14159...), 두번째 인자는 n자리까지만 출력한다는 뜻)
def round_to_n(value, n):
    return round(value, n)

input_list = list(map(int, input("10개의 정수를 입력하세요:").split()))
print("합:", sum(input_list))
print("평균:", sum(input_list) / len(input_list))
print("표본 표준편차:", round_to_n(population_std(input_list), 2))