import os

IGNORE_DIRS = {
    "venv", "__pycache__", ".git", "node_modules"
}

def inspect_project(root="workspace"):
    structure = []

    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        level = current.replace(root, "").count(os.sep)

        structure.append({
            "directory": current,
            "files": files,
            "level": level
        })

    return structure