import datetime
date = datetime.datetime.now()

y, m, d = date.year, date.month, date.day

str_4 = date.year
str_2 = date.month
str_22 = date.day

str_4 = str(str_4)
year_list = []
year_list.append(str_4[2])
year_list.append(str_4[3])



month_list = []

if str_2 <= 9:
    str_2 = str(str_2)
    month_list.append(str_2[0])
    month_list[0] = str(0) + str(month_list[0])

else:
    str_2 = str(str_2)
    month_list.append(str_2[0])
    month_list.append(str_2[1])
    month_list[0] = str(month_list[0]) + str(month_list[1])



day_list = []
if str_22 <= 9:
    str_22 = str(str_22)
    day_list.append(str_22[0])
    day_list[0] = str(0) + str(day_list[0])

else:
    str_22 = str(str_22)
    day_list.append(str_22[0])
    day_list.append(str_22[1])
    day_list[0] = str(day_list[0]) + str(day_list[1])



print("현재 시간은 {}년 {}월 {}일 입니다.".format(str_4, str_2, str_22))
print("지금 태어난 아이의 주민등록번호 앞자리는 : {}{}{}{}".format(year_list[0], year_list[1], month_list[0], day_list[0]))