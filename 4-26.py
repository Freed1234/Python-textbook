def replace_bython_with_python(text):
    new_text = text.replace("Bython", "Python")
    bython_count = text.count("Bython")
    return new_text, bython_count


Bython_list = input("문자열을 입력하세요: ")

new_text, Bython_count = replace_bython_with_python(Bython_list)


print(new_text)
print("Bython 문자열은 모두 {}번 수정했습니다.".format(Bython_count))


'''
1. 문자열을 입력받음.
2. Bython을 Python으로 바꿈.
3. Bython 횟수를 카운트
4. 수정된 문자열을 재출력
'''