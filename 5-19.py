s_list = ['abc', 'bcd', 'abc', 'abba', 'cddc', 'opq', 'opq']
new_s_list = []

for i in s_list:
    if i not in new_s_list:
        new_s_list.append(i)

print(new_s_list)

# 위 for문과 수행하는 역할은 같음    
# for i in s_list:
#     if i in new_s_list:
#         continue