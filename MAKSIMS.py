import sys
import time

def slow_print(text, delay=0.02):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def ask_choice(prompt, options):
    while True:
        print(prompt)
        for key, desc in options.items():
            print(f"{key}) {desc}")
        choice = input("> ").strip()
        if choice in options:
            return choice
        print("Неверный выбор, попробуй ещё.\n")

def intro():
    slow_print("Ты просыпаешься в странной комнате без окон.")
    slow_print("Дверь заперта. На столе лежат три предмета:")
    slow_print("- ключ")
    slow_print("- записка")
    slow_print("- странный куб\n")

def room_first_choice():
    options = {
        "1": "Осмотреть дверь",
        "2": "Взять ключ",
        "3": "Прочитать записку",
        "4": "Осмотреть странный куб"
    }
    return ask_choice("Что будешь делать?", options)

def puzzle_note():
    slow_print("\nТы разворачиваешь записку:")
    slow_print('"Три пути — лишь один верный."')
    slow_print('"Ключ откроет не то, что ты думаешь."')
    slow_print('"Куб покажет путь, если его правильно повернуть."\n')

def puzzle_cube():
    slow_print("\nКуб имеет три грани с символами:")
    slow_print("1) 🔺  2) ⚪  3) ⬛")
    slow_print("На стене надпись: 'Свет всегда побеждает тьму'.\n")

    options = {
        "1": "Повернуть грань с 🔺",
        "2": "Повернуть грань с ⚪",
        "3": "Повернуть грань с ⬛"
    }
    choice = ask_choice("Какую грань повернуть?", options)

    if choice == "2":
        slow_print("\nКуб засветился, и ты слышишь щелчок замка где-то в комнате.")
        return True
    else:
        slow_print("\nКуб нагревается и гаснет. Кажется, это был неверный выбор.")
        return False

def door_interaction(cube_solved, key_taken):
    slow_print("\nТы подходишь к двери.")
    if not cube_solved and not key_taken:
        slow_print("Замок выглядит сложным. Просто ключом его не открыть.")
    elif key_taken and not cube_solved:
        slow_print("Ты пробуешь открыть дверь ключом...")
        slow_print("Ключ ломается в замке. Теперь всё стало только хуже.")
        slow_print("Похоже, это был неверный путь. Ты застрял здесь надолго.")
        game_over(False)

