def sort_words(sentence):
    cleaned = []

    for ch in sentence:
        # 글자가 숫자/문자(한글 포함) 또는 공백이면 그대로 추가
        # isalnum()은 영어, 숫자, 한글 등 문자/숫자에 대해 True를 반환함
        if ch.isalnum() or ch.isspace():
            cleaned.append(ch)
        else:
            # 구두점은 공백으로 대체 -> 인접 단어가 붙지 않게 함
            cleaned.append(' ')

    cleaned_sentence = ''.join(cleaned)

    # 여러 공백을 하나로 합치고 양쪽 공백 제거한 뒤 단어 리스트 생성
    word_list = [w for w in cleaned_sentence.split() if w]

    # 사전순 정렬 (원하면 중복 제거: sorted(set(word_list)))
    sorted_list = sorted(word_list)

    return sorted_list


# 실행 예
sentence = input("여러 단어로 이루어진 글을 입력하세요: ")
result = sort_words(sentence)
print("정렬 결과:", result)
