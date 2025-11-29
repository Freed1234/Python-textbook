def area_and_circumference(r):
    circle_area = 3.14 * r * r
    circle_around = 2 * 3.14 * r
    return circle_area, circle_around




n = int(input("반지름을 입력하시오: "))

while n >= 0:
    area, around = area_and_circumference(n)
    print("원의 넓이: {0:7.3f}, 원의 둘레: {1:7.3f}".format(area, around))

    n = int(input("반지름을 입력하시오: "))
    
    if n < 0:
        print("음수가 입력되어 종료합니다.")
        break


'''
1. 원의 반지름을 입력받음
2. 입력받은 정수객체(반지름) 으로 원의 넓이와 둘레를 구해야 함.
3. 넓이와 둘레를 구한 후 새 반지름 값을 입력받으며 위 과정을 while문을 통해 반복. while n >= 0
4. 음수가 입력될 텍스트 출력 후 반복 종료.
(이 때 while문과 break문을 사용할 것.)


원의 넓이 3.14 * r^2 
둘레 2 *3.14 * r
'''