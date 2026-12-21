from datetime import datetime
from pathlib import Path
import subprocess

note_categories = {}

class Notes:
    def __init__(self, title, status, deadline, estimated_duration):
        self.title = title
        self.status = status
        self.deadline = deadline
        self.estimated_duration = estimated_duration

    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, status):
        match status:
            case 1:
                self._status = "not started"
            case 2:
                self._status = "working"
            case 3:
                self._status = "completed"
            case _:
                raise ValueError


    @property
    def deadline(self):
        return self._deadline   
    
    @deadline.setter
    def deadline(self, deadline):
        self._deadline = datetime.strptime(deadline, "%d-%m-%Y").date()


    @property
    def estimated_duration(self):
        return self._estimated_duration

    @estimated_duration.setter
    def estimated_duration(self, estimated_duration):
        if estimated_duration < 0:
            raise ValueError
        self._estimated_duration = estimated_duration


def clear_terminal():
    subprocess.run(["clear"])

def view_note_cotegories():
    folder = Path("notes")
    print("Choose a category:")
    for category_number, category in enumerate(folder.glob("*.md"), start=1):
        if category.is_file():
            note_categories[category_number] = category.name[:-3]
            print(f"{category_number}. {note_categories[category_number]}")


def create_notes():
    view_note_cotegories()
    num_new_caterory = max(note_categories) + 1
    print(f"{num_new_caterory}. other")

    command = int(input())
    clear_terminal()

    if command == num_new_caterory:
        note_categories[num_new_caterory] = input("Please enter a category name:")
    
    title = input("Note title: ")
    while True:
        try:
            deadline = input("Deadline date (DD-MM-YYYY): ")
            datetime.strptime(deadline, "%d-%m-%Y") 
            break
        except ValueError:
            print("Deadline date must be (DD-MM-YYYY)!")

    while True:
        try:
            estimated_duration = int(input("Estimated duration (minutes): "))
            if estimated_duration < 0:
                raise ValueError
            break
        except ValueError:
            print("Duration must be zero or greater!")

    note = Notes(title, 1, deadline, estimated_duration)
    with open(f"notes/{note_categories[command]}.md", "a") as file:
        file.write(f"{note.title}\t{note.status}\t{note.deadline}\t{note.estimated_duration}\n")

# def view_notes():
    
def menu():
    print("1 - create note\n2 - View all notes")
    command = int(input())
    clear_terminal()
    match command:
        case 1:
            create_notes()
        case 2:
            view_note_cotegories()

menu()
