import math


def calculate_factorial(number: int) -> int:
    return math.factorial(number)


def main():
    user_input = input("Введите положительное целое число: ")

    try:
        number = int(user_input)

        if number < 0:
            print("Ошибка: число не должно быть отрицательным.")
            return

        result = calculate_factorial(number)
        print(f"Факториал числа {number} = {result}")

    except ValueError:
        print("Ошибка: нужно ввести целое число.")


if __name__ == "__main__":
    main()
