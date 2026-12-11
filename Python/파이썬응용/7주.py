# 복습 1) 여러 개의 연속 숫자를 입력 받아서 입력데이터의 수, 총합, 평균을 리턴하는 함수를 작성하라.
# 이 때 첫 번째 데스트 데이터는 44, 23, 87, 69, 92, 84이다. ( 테스트데이터: 3개이상 사용하라.
# 출력형식은 다음과 같다.

# 입력 데이터의 수 : XX
# 총 합 : XX
# 평 균 : XX

numbers = list(map(int, input("숫자 입력 (ex: 24, 34, 55) : ").split(',')))

avg = sum(numbers) // len(numbers)

print(f"입력 데이터의 수 : {len(numbers)}")
print(f"총 합 : {sum(numbers)}")
print(f"평 균 : {avg}")