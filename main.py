
def calculator():
    print("Введіть два числа через Enter з якими потрібно провести математичні дії")
    num1 = int(input())
    num2 = int(input())
    print("Виберіть Яку дія потрібно створити "
          " 1 Додавання"
          " 2 Ділення"
          " 3 Віднімання"
          " 4 Множення ")
    action = int(input())

    def add(num1: int, num2: int) -> int:
        return num1 + num2

    def sub(num1: int, num2: int) -> int:
        return num1 - num2

    def mul(num1: int, num2: int) -> int:
        return num1 * num2

    def div(num1: int, num2: int) -> int:
        if num2 == 0:
            return "Ділення на нуль неможливе"
        return num1 / num2

    if action == 1:
        print(add(num1, num2))
    elif action == 2:
        print(div(num1, num2))
    elif action == 3:
        print(sub(num1, num2))
    elif action == 4:
        print(mul(num1, num2))
    else:
        print("ТакоЇ діЇ немає")

def choose_action():
    return str(input("Якщо бажаєте продовжити введіть Y, якщо бажаєте завершити введіть N")).lower().strip()


while True:
    calculator()
    if choose_action() == "n":
        print("Робота калькулятора звершена")
        break


