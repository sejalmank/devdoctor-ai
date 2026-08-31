import os


def analyze_structure(project_path):

    architecture = []
    architecture_score = 100

    # README
    if not os.path.exists(os.path.join(project_path, "README.md")):

        architecture_score -= 10

        architecture.append({

            "title": "README Missing",

            "description": "Add a README.md describing installation, usage and project architecture.",

            "severity": "High",

            "icon": "fa-book"

        })

    # requirements.txt
    if not os.path.exists(os.path.join(project_path, "requirements.txt")):

        architecture_score -= 8

        architecture.append({

            "title": "requirements.txt Missing",

            "description": "Create requirements.txt so dependencies can be installed easily.",

            "severity": "Medium",

            "icon": "fa-box"

        })

    # tests folder
    if not os.path.exists(os.path.join(project_path, "tests")):

        architecture_score -= 7

        architecture.append({

            "title": "Tests Folder Missing",

            "description": "Create a tests folder to improve maintainability.",

            "severity": "Medium",

            "icon": "fa-vial"

        })

    # config.py
    if not os.path.exists(os.path.join(project_path, "config.py")):

        architecture_score -= 5

        architecture.append({

            "title": "Configuration File Missing",

            "description": "Move configuration into config.py.",

            "severity": "Low",

            "icon": "fa-gear"

        })

    architecture_score = max(0, architecture_score)

    return architecture, architecture_score