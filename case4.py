import random

# Кейс-задача №4
# Простая игра "Угадай число"
# Программа:
# - случайно выбирает число от 1 до 100
# - запрашивает предположение пользователя
# - сообщает число слишком маленькое или слишком большое
# - завершает игру после угадывания или окончания попыток


def main():
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("Добро пожаловать в игру 'Угадай число'!")
    print("Я загадал число от 1 до 100.")
    print(f"У вас есть {max_attempts} попыток.")

    while attempts < max_attempts:
        user_input = input("Введите ваше предположение: ").strip()

        if not user_input:
            print("Ошибка: ввод не должен быть пустым.")
            continue

        try:
            guess = int(user_input)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue

        if guess < 1 or guess > 100:
            print("Ошибка: число должно быть от 1 до 100.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"Поздравляю! Вы угадали число {secret_number} за {attempts} попыток.")
            return
        elif guess < secret_number:
            print("Слишком маленькое число.")
        else:
            print("Слишком большое число.")

        print(f"Осталось попыток: {max_attempts - attempts}")

    print(f"Вы проиграли. Загаданное число было: {secret_number}")


if __name__ == "__main__":
    main()