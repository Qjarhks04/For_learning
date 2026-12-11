# 준비학습 1-1) 파이썬의 데이터 타입의 종류와 특징을 아는 대로 쓰세요
#예 char – 한 개의 문자
# int, char, string, bool, float, list, dict, tuple

# 1-2) “ Hello!!! ‘Python~!’ ” 을 출력하는 명령어를 쓰세요
print('" Hello!!! \'Python~!\' "')

# 1-3) age에 자신의 나이를 입력하고
#20세 미만이면 "청소년 할인 가능합니다."를 출력하고
#그렇지 않으면 "성인 요금을 납부하세요"를 출력하라

age = int(input('나이를 입력하세요 : '))
if age < 20:
    print('청소년 할인이 가능합니다.')
else:
    print('성인 요금을 납부하세요.')