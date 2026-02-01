def calculator():
    print("=" * 40)
    print("КАЛЬКУЛЯТОР")
    print("=" * 40)
    print("Доступные операции: +, -, *, /")
    print("Для выхода введите 'q'")
    print("=" * 40)

    while True:
        try:
            num1 = input("Введите первое число (или 'q' для выхода): ")
            if num1.lower() == 'q':
                break

            operator = input("Введите операцию (+, -, *, /): ")
            if operator.lower() == 'q':
                break

            num2 = input("Введите второе число (или 'q' для выхода): ")
            if num2.lower() == 'q':
                break

            num1 = float(num1)
            num2 = float(num2)

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                    continue
                result = num1 / num2
            else:
                print("Ошибка: неизвестная операция!")
                continue

            print(f"Результат: {num1} {operator} {num2} = {result}")
            print("-" * 40)

        except ValueError:
            print("Ошибка: введите корректное число!")
        except KeyboardInterrupt:
            print("\nПрограмма завершена.")
            break
        except Exception as e:
            print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    calculator()