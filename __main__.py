
from classes.librarian import Librarian
from model.model import Model
import os, time

def main():    
    arcthurus = Librarian("Arcthurus")
    arcthurus.grab_all_files("../../Pictures", "Arquivos", "txt")

if __name__ == "__main__":
    main()
