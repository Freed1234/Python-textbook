def unit_fraction(frac):
    if not (0 < frac < 1):
        raise ValueError("0보다 크고 1보다 작은 소수를 입력하세요.")
    
    closest_denominator = 1
    closest_value = 1.0  # Start with the largest possible unit fraction (1/1)
    
    for denominator in range(2, 10000):  # Arbitrary upper limit for search
        unit_value = 1 / denominator
        if abs(unit_value - frac) < abs(closest_value - frac):
            closest_value = unit_value
            closest_denominator = denominator
    
    return closest_denominator, closest_value

    
n = float(input("1보다 작은 소수값을 입력하세요: "))
denominator, unit_value = unit_fraction(n)
print(f"가장 가까운 단위분수는 1/{denominator}이며, 소수값으로는 {unit_value}입니다.")



'''

1. 분자가 1인 분수를 단위분수라고 함.
2. 1보다 작은 소수값이 주어진다고 할 때 이 소수값에 가장 가까운 단위분수를 찾는 함수 def unit_fraction(frac)을 구현하자
3. 예를 들어 0.27이 주어지면, 1/3은 0.3333... 1/4는 0.25이며 1/5는 0.2이므로 1/4가 가장 가까운 단위분수이다.
4. 이렇게 가장 가까운 단위분수를 찾아 출력하고, 이 단위분수를 소수값으로 표현한 결과도 같이 출력하라

최댓값을 높이고 싶은데 어떻게 하지
'''