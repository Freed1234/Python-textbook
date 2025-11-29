n = int(input("n을 입력하세요:"))

input_list = list(map(int, input(f"{n}개의 정수를 입력하세요:").split()))

print("합:", sum(input_list))
print("평균:", sum(input_list) / len(input_list))
print("최댓값:", max(input_list))
print("최솟값:", min(input_list))