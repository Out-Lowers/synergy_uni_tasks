import random

# Кейс-задача №3
# Цель программы:
# Создать игру, в которой пользователь должен угадать случайное число от 1 до 100.

# Основные функции:
# 1. генерация случайного числа
# 2. ввод числа пользователем
# 3. проверка числа
# 4. вывод подсказок: слишком большое или слишком маленькое число
# 5. ограничение количества попыток
# 6. возможность повторной игры

# Алгоритм:
# 1. Генерируется случайное число от 1 до 100
# 2. Пользователь вводит число
# 3. Программа сравнивает введенное число с загаданным
# 4. Если число меньше нужного, то выводится подсказка
# 5. Если больше, то тоже выводится подсказка
# 6. Если число угадано, то игра завершается победой
# 7. Если попытки закончились, то игра завершается поражением

# Игровая логика:
# 1. дается ограниченное число попыток
# 2. после нескольких неудачных попыток можно дать дополнительную подсказку
# 3. отображается количество оставшихся попыток


def get_valid_number(min_value: int, max_value: int) -> int:
    """Запрашивает у пользователя корректное целое число в заданном диапазоне."""
    while True:
        user_input = input(f"Введите число от {min_value} до {max_value}: ").strip()

        if not user_input:
            print("Ошибка: ввод не должен быть пустым.")
            continue

        try:
            number = int(user_input)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue

        if number < min_value or number > max_value:
            print(f"Ошибка: число должно быть в диапазоне от {min_value} до {max_value}.")
            continue

        return number


def play_game():
    min_number = 1
    max_number = 100
    max_attempts = 10
    secret_number = random.randint(min_number, max_number)
    attempts_used = 0

    print("\nДобро пожаловать в игру 'Угадай число'!")
    print(f"Я загадал число от {min_number} до {max_number}.")
    print(f"У вас есть {max_attempts} попыток.")

    while attempts_used < max_attempts:
        print(f"\nОсталось попыток: {max_attempts - attempts_used}")
        guess = get_valid_number(min_number, max_number)
        attempts_used += 1

        if guess < secret_number:
            print("Слишком маленькое число.")
        elif guess > secret_number:
            print("Слишком большое число.")
        else:
            print(f"Поздравляю! Вы угадали число {secret_number} за {attempts_used} попыток!")
            return

        # Дополнительная подсказка после 5-й попытки
        if attempts_used == 5:
            if secret_number <= 50:
                print("Подсказка: загаданное число находится в диапазоне от 1 до 50.")
            else:
                print("Подсказка: загаданное число находится в диапазоне от 51 до 100.")

    print(f"\nПопытки закончились. Вы проиграли. Загаданное число было: {secret_number}")


def main():
    while True:
        play_game()
        again = input("\nХотите сыграть ещё раз? (да/нет): ").strip().lower()

        if again not in ("да", "д", "yes", "y"):
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    main()