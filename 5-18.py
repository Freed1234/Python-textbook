def shortest_first(strings):
    if not strings:  # 빈 리스트면 None 반환(원하면 ""로 바꿔도 됨)
        return None

    best = strings[0]
    best_len = len(best)

    for s in strings[1:]:
        L = len(s)
        if L < best_len:  # 더 짧을 때만 갱신 (같으면 유지 → 가장 앞 것 보존)
            best = s
            best_len = L
    return best

s_list = ['abc', 'bcd', 'bcdefg', 'abba', 'cddc', 'opq']
print(shortest_first(s_list))  # abc
