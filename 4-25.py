s1 = 'Kang Young Min'
s2 = ' Kang Young-Min'
s3 = 'Park Dong Min'
s4 = 'Park Dong-Yun'

s1_clean = s1.replace(' ', '').replace('-', '').upper()
s2_clean = s2.replace(' ', '').replace('-', '').upper()
s3_clean = s3.replace(' ', '').replace('-', '').upper()
s4_clean = s4.replace(' ', '').replace('-', '').upper()

print('{}(은)는 {}(으)로 수정됨'.format(s1, s1_clean))
print('{}(은)는 {}(으)로 수정됨'.format(s2, s2_clean))
print('{}(은)는 {}(으)로 수정됨'.format(s3, s3_clean))
print('{}(은)는 {}(으)로 수정됨'.format(s4, s4_clean))

print('{} : {}개의 N이 나타남'.format(s1_clean, s1_clean.count('N')))
print('{} : {}개의 N이 나타남'.format(s2_clean, s2_clean.count('N')))
print('{} : {}개의 N이 나타남'.format(s3_clean, s3_clean.count('N')))
print('{} : {}개의 N이 나타남'.format(s4_clean, s4_clean.count('N')))

'''
1. s1 ~ s4까지 이름을 나타내는 문자열 네 개 생성
2. 각 문자열마다 공백과 하이픈을 제거한 후 공백없이 대문자로 변환 후 저장.
3. n에서 n으로 변경됨이라는 출력문을 각각 출력 후
4. 각 이름마다 N이 포함된 횟수를 출력
'''