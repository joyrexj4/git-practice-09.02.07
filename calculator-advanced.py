while True:
    try:
        a = int(input("Введите число: "))
        b = int(input("Введите другое число: "))

        selection = input("Выберите операцию (+, *): ")

        if selection == '+':
            print(f"{a} + {b} = {a+b}")
            break
        elif selection == '*':
            print(f"{a} * {b} = {a*b}")
            break
        else:
            print("Неизвестный оператор\n")
    except ValueError:
        print("Вводить можно только целые числа\n")