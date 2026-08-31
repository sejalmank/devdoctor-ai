import os


FRAMEWORKS = {

    "django": {
        "detect": ["manage.py"],
        "required": [
            ("file", "manage.py"),
            ("folder", "templates"),
            ("folder", "static"),
            ("file", "requirements.txt"),
            ("file", "README.md"),
            ("file", ".gitignore")
        ]
    },

    "flask": {
        "detect": ["app.py"],
        "required": [
            ("file", "app.py"),
            ("folder", "templates"),
            ("folder", "static"),
            ("file", "requirements.txt"),
            ("file", "README.md"),
            ("file", ".gitignore")
        ]
    },

    "fastapi": {
        "detect": ["main.py"],
        "required": [
            ("file", "main.py"),
            ("folder", "routers"),
            ("folder", "models"),
            ("folder", "schemas"),
            ("file", "requirements.txt"),
            ("file", "README.md"),
            ("file", ".gitignore")
        ]
    }

}


def detect_framework(project_path):

    existing = set()

    for root, dirs, files in os.walk(project_path):

        existing.update(files)
        existing.update(dirs)

    if "manage.py" in existing:
        return "django"

    if "app.py" in existing:
        return "flask"

    if "main.py" in existing:
        return "fastapi"

    return "python"

def compare_project_structure(project_path, framework):

    existing = set()

    # Get all files and folders
    for root, dirs, files in os.walk(project_path):

        existing.update(files)
        existing.update(dirs)

    # If no framework detected
    if framework == "python":

        comparison = []

        for item in sorted(existing):

            comparison.append({
                "name": item,
                "exists": True,
                "type": (
                    "folder"
                    if os.path.isdir(os.path.join(project_path, item))
                    else "file"
                )
            })

        # No extra files for generic Python project
        extra_files = []

        return comparison, extra_files, 100

    # Get required structure
    required = FRAMEWORKS[framework]["required"]

    comparison = []

    # Compare required files/folders
    for item_type, name in required:

        found = name in existing

        comparison.append({
            "name": name,
            "type": item_type,
            "exists": found
        })

    # Find extra files/folders
    required_names = {
        name
        for item_type, name in required
    }

    extra_files = []

    for item in sorted(existing):

        if item not in required_names:
            extra_files.append(item)

    # Calculate score
    total = len(comparison)

    present = sum(
        1
        for item in comparison
        if item["exists"]
    )

    if total > 0:
        structure_score = round(
            (present / total) * 100
        )
    else:
        structure_score = 100

    # IMPORTANT:
    # Return exactly 3 values
    return comparison, extra_files, structure_score