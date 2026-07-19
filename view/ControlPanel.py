
from classes.librarian import Librarian

def control_panel():
    command = input(f"\n\n1) - Organize\n2) - Inspect\n3) - Exit")

    arcthurus = Librarian("Arcthurus")

    match(command):
        case 1: arcthurus.organize()
        case 2: arcthurus.inspect()
        case 3: print("Program closed..."); exit()

control_panel()
