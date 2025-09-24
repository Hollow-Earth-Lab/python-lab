# encoding: utf-8
import sys

def main():
    try:
        user_input = input("Введите строку: ")
        print()
        print("Вы ввели:", user_input)

    except Exception as e:
        print()
        print("Ошибка при вводе:", e, file=sys.stderr)

if __name__ == "__main__":
    main()
