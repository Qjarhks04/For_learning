# 1-1. 클래스, 객체, 생성자, 상속, 메서드 오버라이팅의 용어를 설명하세요
# 클래스 : 객체를 만들기 위한 설계도 또는 틀
# 객체 : 클래스(설계도)를 바탕으로 실제 만들어진 인스턴스이다.
# 상속 : 기존 클래스(부모 클래스)의 속성과 메서드를 새로운 클래스(자식 클래스)가 물려받아 기능을 확장하거나 재사용하는 것
# 메서드 오버라이팅 : 부모 클래스한테 물려받은 메서드를 자식 클래스에서 재정의하여 변경하는 것

# 1-2. 두 수를 입력받아 곱셈과 나눗셈 연산하는 클래스를 정의하고 결과를 출력하는 클래스를 생성하세요
class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def mul(self):
        print(f"곱셈 결과 : {self.num1 * self.num2}")

    def div(self):
        print(f"나눗셈 결과 : {self.num1 / self.num2}")

# 3. 위 클래스를 상속 받아서, 두 수에 대한 정수 나눗셈하는 기능을 추가한 클래스를 생성하세요
class SubCalculator(Calculator):
    def floor_div(self):
        print(f"정수 나눗셈 결과 : {self.num1 // self.num2}")

# 4. 메소드 오버라이팅을 사용하여, 피젯수가 0이 아니면 결과를 출력, 그렇지 않으면 "입력 오류" 출력하는 클래스를 생성하세요
class SafeCalculator(SubCalculator):
    def div(self):
        if self.num2 != 0:
            print(f"나눗셈 결과 : {self.num1 / self.num2}")
        else:
            print("입력 오류")
    
    def floor_div(self):
        if self.num2 != 0:
            print(f"정수 나눗셈 결과 : {self.num1 // self.num2}")
        else:
            print("입력 오류")

# 실행결과

num1, num2 = map(int, input("숫자 2개 입력(ex: 23 10) : ").split())

cal1 = Calculator(num1, num2)
cal1.mul()
if num2 != 0:
    cal1.div()

cal2 = SubCalculator(num1, num2)
if num2 != 0:
    cal2.floor_div()

cal3 = SafeCalculator(num1, num2)
cal3.div()
cal3.floor_div()