import os

def read_instructions(root="workspace"):
    path = os.path.join(root, "AGENTS.md")

    if not os.path.exists(path):
        return "No project instructions found."

    with open(path, "r", encoding="utf-8") as file:
        return file.read()