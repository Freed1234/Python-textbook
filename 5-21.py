src = 'a2b3c6a2c3f1g1'

compressed = ""     # 압축 결과를 저장할 변수


if src == "":   # 빈 문자열일 경우
    print("''") # 빈 문자열 출력

else:
    for i in range(0, len(src), 2):
        char = src[i]
        count = src[i + 1]
        compressed += char * int(count)

    print(f"'{compressed}'")