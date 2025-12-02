# FILE: init_git_repo.py

import subprocess
import os

def run(cmd):
    print(f"\n→ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("Error:", result.stderr)

def setup_git_repo():
    os.chdir("my_project")

    run("git init")
    run("git add .")
    run('git commit -m "Initial commit with project files"')

if __name__ == "__main__":
    setup_git_repo()
