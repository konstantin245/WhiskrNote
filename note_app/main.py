from datetime import datetime
from pathlib import Path
import subprocess

note_categories = {}

class Notes:
    def __init__(self, title, status, deadline):
        self.title = title
        self.status = status
        self.deadline = deadline

    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, status):
        match status:
            case 1:
                self._status = "not_started"
            case 2:
                self._status = "working"
            case 3:
                self._status = "completed"
            case _:
                raise ValueError("Status must be 1, 2, or 3")


    @property
    def deadline(self):
        return self._deadline   
    
    @deadline.setter
    def deadline(self, deadline):
        self._deadline = datetime.strptime(deadline, "%d-%m-%Y").date()


def clear_terminal():
    subprocess.run(["clear"])

# def show_note_cotegories():
    
def create_notes():
    folder = Path("notes")
    print("Choose a category:")
    for category_number, category in enumerate(folder.glob("*.md"), start=1):
        if category.is_file():
            note_categories[category_number] = category.name[:-3]
    category_number += 1
    note_categories[category_number] = "other"

    for key, value in note_categories.items():
        print(f"{key}. {value}")

    command = int(input())
    clear_terminal()

    if command == category_number:
        note_categories[category_number] = input("Please enter a category name:")
    with open(f"notes/{note_categories[command]}.md", "a") as file:
        title = input("Note title: ")
        deadline = input("Deadline date (DD-MM-YYYY): ")
        note = Notes(title, 1, deadline)
        file.write(f"{note.title} {note.status} {note.deadline}\n")

# def view_notes():
    
def menu():
    print("1 - create note\n2 - View all notes")
    command = int(input())
    clear_terminal()
    match command:
        case 1:
            create_notes()
        # case 2:
        #     view_notes()

menu()
