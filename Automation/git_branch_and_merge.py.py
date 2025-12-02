# FILE: git_branch_and_merge.py

import subprocess
import os

def run(cmd):
    print(f"\n→ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("Error:", result.stderr)

def manage_branches():
    os.chdir("my_project")

    run("git branch dev")
    run("git checkout dev")

    run("git checkout main")
    run("git merge dev")

if __name__ == "__main__":
    manage_branches()
