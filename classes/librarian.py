
import os, shutil
from classes.seekers import Seeker
from model.model import Model

class Librarian(Seeker):
    def _init__(self, name: str) -> None:
        super().__init__(name)

    def isMissing(self, path: str, docName: str) -> bool:
        return os.listdir(path) == list(Model.query(docName))
    
    def grab_all_files(self, path: str, dir_name: str, file_extension: str) -> None:
        dir_path = os.path.join(path, dir_name)

        if dir_name not in os.listdir(path):
            pass
            # os.mkdir(dir_path)

        for root, dirs, files in os.walk(path):
            for file in files:
                if file.endswith(file_extension.lower()):
                    print(root)
                    print(files)

                    current_path = os.path.join(root, file)
                    print(current_path)

                    destination = os.path.join(dir_path, file)
                    print(destination, "\n---\n")

    def organize_dir(self) -> None:
        path: str = input("\n\nEnter directory path: \n\n")
        dir_name: str = input("\n\nName the storage directory: \n\n")
        file_extension: str = input("\n\nWhich type of file do you wish to organize? (pdf, pptx, docx or others)\n\n")

        dir_content = os.listdir(path)

        files = [file for file in dir_content if file.endswith(file_extension.lower())]

        dir_path = os.path.join(path, dir_name)
        
        if dir_name not in dir_content:
            os.mkdir(dir_path)

        for file in files:
            current_path = os.path.join(path, file)
            finalPath = os.path.join(dir_path, file)

            Model.register_doc(file)
            shutil.move(current_path, finalPath)

        print(f"\n{file_extension}: {files}")

    def inspect(self) -> None:
        path: str = input("\n\nEnter directory path: \n\n")

        dir_content = os.listdir(path)
        print(dir_content)
