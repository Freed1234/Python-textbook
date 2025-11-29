# 사용자에게 정사각형의 한 변 길이를 나타낼 n을 입력받는다.
n = int(input('n을 입력하시오: '))

# 유효한 범위(2~9)가 아니면 경고 메시지만 출력하고 종료한다.
if n <= 1 or n >= 10:
    print("n은 2 이상 9 이하의 정수여야 합니다.")

else:
    # 1부터 n^2까지의 연속된 숫자 목록을 만든다.
    n_list = list(range(1, n ** 2 + 1))

    # 각 행을 순회하며 출력할 값을 준비한다.
    for i in range(n):
        # 한 행에 들어갈 시작 인덱스를 계산해 슬라이스를 잡는다.
        start = i * n
        row_items = n_list[start:start + n]

        # 짝수 번째 행(1-base)일 때는 오른쪽에서 왼쪽으로 보이도록 역순 정렬.
        if (i + 1) % 2 == 0:
            row_items.reverse()

        # 현재 행의 숫자들을 공백으로 이어붙여 출력한다.
        print(' '.join(map(str, row_items)))






n = int(input('n을 입력하시오: '))

if n <= 1 or n >= 10:
    print("n은 2 이상 9 이하의 정수여야 합니다.")

else:
    n_list = list(range(1, n ** 2 + 1))

    for i in range(n):
        start = i * n
        row_items = n_list[start:start + n]

        if (i + 1) % 2 == 0:
            row_items.reverse()

        print(' '.join(map(str, row_items)))
