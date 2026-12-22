from datetime import datetime
from pathlib import Path
import re

note_categories = {}

class Note:
    def __init__(self, title, status, difficulty, estimated_duration, deadline):
        self.title = title
        self.status = status
        self.difficulty = difficulty
        self.estimated_duration = estimated_duration
        self.deadline = deadline

    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, status):
        match status:
            case 1:
                self._status = "Не начата"
            case 2:
                self._status = "В процессе"
            case 3:
                self._status = "Выполнена"
            case _:
                raise ValueError
            
    @property
    def difficulty(self):
        return self._difficulty
    
    @difficulty.setter
    def difficulty(self, difficulty):
        self._difficulty = difficulty

    @property
    def estimated_duration(self):
        return self._estimated_duration

    @estimated_duration.setter
    def estimated_duration(self, estimated_duration):
        if estimated_duration != None and estimated_duration < 0:
            raise ValueError
        self._estimated_duration = estimated_duration

    
    @property
    def deadline(self):
        return self._deadline   
    
    @deadline.setter
    def deadline(self, deadline):
        if deadline == None:
            self._deadline = None
        else:
            self._deadline = datetime.strptime(deadline, "%d-%m-%Y").date()

    


def clear_terminal():
    print("\x1b[2J\x1b[H\x1b[3J", end="", flush=True)


def view_note_categories():
    note_categories = {}
    folder = Path("notes")
    print("Choose a category:")
    for category_number, category in enumerate(folder.glob("*.md"), start=1):
        if category.is_file():
            note_categories[category_number] = category.stem
            print(f"{category_number}. {note_categories[category_number]}")
    return note_categories

def ask_category_choice(left_limit, right_limit):
    while True:
        try:
            cmd = int(input())
            if cmd < left_limit or cmd > right_limit:
                raise ValueError
            break
        except ValueError:
            print(f"Введите число от {left_limit} до {right_limit} включительно!")
    clear_terminal()
    return cmd

def note_type():
    print("1 - Быстрая заметка\n2 - Задача с оценкой\n3 - Задача с дедлайном")
    cmd = ask_category_choice(1, 3)
    return cmd

def create_note():
    n_type = note_type()
    note_categories = view_note_categories()
    cmd_new_category = max(note_categories, default=0) + 1
    print(f"{cmd_new_category}. Другое\n0. Выход")

    cmd = ask_category_choice(0, cmd_new_category)
    deadline = None
    estimated_duration = None
    difficulty = None

    if cmd == cmd_new_category:
        while True:
            note_categories[cmd_new_category] = input("Введите название категории: ")
            if len(note_categories[cmd_new_category].strip()) != 0:
                break
    elif cmd == 0:
        return
    
    title = input("Название заметки: ")
    if n_type in (2,3):
        while True:
            try:
                difficulty = input("Введите сложность от 1 до 5 включительно: ")
                if difficulty == "" and n_type == 3:
                    difficulty = None
                    break
                difficulty = int(difficulty)
                if difficulty < 1 or difficulty > 5:
                    raise ValueError
                break
            except ValueError:
                print("Сложность должна быть числом от 1 до 5 включительно!")

        while True:
            try:
                estimated_duration = input("Примерное время выполнения (минуты): ")
                if estimated_duration == "" and n_type == 3:
                    estimated_duration = None
                    break
                estimated_duration = int(estimated_duration)
                if estimated_duration < 0:
                    raise ValueError
                break
            except ValueError:
                print("Примерное время выполнения должно быть 0 или больше!")

    if n_type == 3:
        while True:
            try:
                deadline = input("Дата дедлайна (ДД-ММ-ГГГГ): ")
                if re.fullmatch(r"[0-9]{2}-[0-9]{2}-[0-9]{4}", deadline):
                    datetime.strptime(deadline, "%d-%m-%Y") 
                else: 
                    raise ValueError
                break
            except ValueError:
                print("Дедлайн должен быть записан в виде (ДД-ММ-ГГГГ)!")

    note = Note(title, 1, difficulty, estimated_duration, deadline)
    with open(f"notes/{note_categories[cmd]}.md", "a") as file:
        file.write(f"## {note.title}\n\n")
        file.write(f"- **Статус** — {note.status}\n")
        if note.difficulty != None:
            file.write(f"- **Сложность** — {note.difficulty}\n")
        if note.estimated_duration != None:
            file.write(f"- **Примерная длительность** - {note.estimated_duration} мин\n")
        if note.deadline != None:
            file.write(f"- **Срок сдачи** — {note.deadline.strftime('%d-%m-%Y')}\n")
        print()


def view_all_notes():
    folder = Path("notes")
    for category in folder.glob("*.md"):
        print(f"=== {category.stem} ===")
        with open (f"{category}", "r") as file:
            print(file.read(), end="")
        print()
    input("Нажмите Enter, чтобы вернуться в меню.")


def view_category():
    while True:
        note_categories = view_note_categories()
        print("0. Назад")
        cmd = ask_category_choice(0, max(note_categories, default=0))

        if cmd == 0:
            return

        with open(f"notes/{note_categories[cmd]}.md", "r") as file:
            print(file.read(), end="")
        input()
        clear_terminal()


def menu():
    while True:
        clear_terminal()
        print("1 - Создать заметку\n2 - Посмотреть все заметки\n3 - Посмотреть конкретную категорию\n0 - Выход")
        cmd = ask_category_choice(0, 3)
        match cmd:
            case 1:
                create_note()
            case 2:
                view_all_notes()
            case 3:
                view_category()
            case 0:
                break

menu()
