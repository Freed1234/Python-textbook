# 카운트 사용

s_list = []
new_s_list = []

# src = "aaaabbb"


# for i in s_list:    #s_list를 반복
#     if i not in new_s_list:   #new_s_list에 i가 없으면
#         new_s_list.append(i)  #new_s_list에 i 추가

# for i in src:
#     s_count = src.count(i)


# print(f"{i}{s_count}")


# 문자열 압축
src = 'aaaavccccaaaaaccfg'

compressed = ""  # 압축 결과를 저장할 변수
count = 1  # 반복 횟수 초기화

if src == "":
    print("''")

else:
    for i in range(1, len(src)):
        if src[i] == src[i - 1]:  # 이전 문자와 동일하면
            count += 1  # 반복 횟수 증가
        else:
            compressed += src[i - 1] + str(count)  # 이전 문자와 반복 횟수 추가
            count = 1  # 반복 횟수 초기화

    # 마지막 문자 처리
    compressed += src[-1] + str(count)

    print(f"'{compressed}'")