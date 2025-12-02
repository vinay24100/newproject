# FILE: create_folder_and_files.py

import os

def create_project_structure():
    project_folder = "my_project"
    os.makedirs(project_folder, exist_ok=True)
    print("✔ Folder created:", project_folder)

    files = ["file1.txt", "file2.txt", "script.py"]

    for filename in files:
        path = os.path.join(project_folder, filename)
        with open(path, "w") as f:
            f.write(f"This is {filename}\n")
        print("✔ Created:", path)

if __name__ == "__main__":
    create_project_structure()
