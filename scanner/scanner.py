import os
import ast
import sys

from scanner.security_analyzer import scan_security
from scanner.code_smells import detect_code_smells

def build_project_tree(project_path):
    tree = []

    # Add root folder only once
    tree.append({
        "type": "folder",
        "name": os.path.basename(project_path),
        "padding": 0
    })

    for root, dirs, files in os.walk(project_path):

        level = os.path.relpath(root, project_path).count(os.sep)

        # Skip the root because we already added it
        if level > 0:
            tree.append({
                "type": "folder",
                "name": os.path.basename(root),
                "padding": level * 25
            })

        dirs.sort()
        files.sort()

        for file in files:
            tree.append({
                "type": "file",
                "name": file,
                "padding": (level + 1) * 25
            })

    return tree

def get_recommended_structure(project_type):

    if project_type == "Flask":

        return [
            "📁 Project",
            "├── 🐍 app.py",
            "├── 📄 requirements.txt",
            "├── 📄 README.md",
            "├── 📄 .gitignore",
            "├── 📁 scanner",
            "├── 📁 templates",
            "├── 📁 static",
            "│   ├── 📁 css",
            "│   ├── 📁 js",
            "│   └── 📁 images",
            "└── 📁 tests"
        ]

    elif project_type == "Django":

        return [
            "📁 Project",
            "├── manage.py",
            "├── requirements.txt",
            "├── README.md",
            "├── app/",
            "├── templates/",
            "├── static/",
            "└── tests/"
        ]

    elif project_type == "FastAPI":

        return [
            "📁 Project",
            "├── main.py",
            "├── requirements.txt",
            "├── routers/",
            "├── models/",
            "├── static/",
            "└── tests/"
        ]

    elif project_type == "React":

        return [
            "📁 Project",
            "├── package.json",
            "├── src/",
            "├── public/",
            "├── assets/",
            "└── README.md"
        ]

    else:

        return [
            "📁 Project",
            "├── main.py",
            "├── requirements.txt",
            "├── README.md",
            "├── src/",
            "└── tests/"
        ]

def get_structure_suggestions(project_path):

    suggestions = []

    checks = [
        ("README.md", "Add a README.md file to explain the project."),
        ("requirements.txt", "Create requirements.txt using 'pip freeze > requirements.txt'."),
        (".gitignore", "Add a .gitignore file to ignore unnecessary files.")
    ]

    for file_name, message in checks:
        if not os.path.exists(os.path.join(project_path, file_name)):
            suggestions.append({
                "status": "missing",
                "title": f"{file_name} is missing",
                "message": message
            })

    folders = [
        ("templates", "Create a templates folder for HTML files."),
        ("static", "Create a static folder for CSS, JS, and images."),
        ("tests", "Add a tests folder for unit testing.")
    ]

    for folder_name, message in folders:
        if not os.path.isdir(os.path.join(project_path, folder_name)):
            suggestions.append({
                "status": "warning",
                "title": f"{folder_name}/ folder is missing",
                "message": message
            })

    return suggestions

def get_structure_changes(project_path):

    changes = []

    # Files
    if not os.path.exists(os.path.join(project_path, "README.md")):
        changes.append("➕ Create README.md to document the project.")

    if not os.path.exists(os.path.join(project_path, "requirements.txt")):
        changes.append("➕ Generate requirements.txt using pip freeze.")

    if not os.path.exists(os.path.join(project_path, ".gitignore")):
        changes.append("➕ Add .gitignore to ignore unnecessary files.")

    # Folders
    if not os.path.isdir(os.path.join(project_path, "templates")):
        changes.append("📁 Create templates/ folder for HTML files.")

    if not os.path.isdir(os.path.join(project_path, "static")):
        changes.append("📁 Create static/ folder for CSS, JS and images.")

    if not os.path.isdir(os.path.join(project_path, "tests")):
        changes.append("🧪 Create tests/ folder for unit testing.")

    # Python file naming
    if os.path.exists(os.path.join(project_path, "main.py")) and \
       not os.path.exists(os.path.join(project_path, "app.py")):

        changes.append("🔄 Rename main.py to app.py (recommended for Flask projects).")

    return changes

def detect_project_type(project_path):

    project_type = "Python"

    for root, dirs, files in os.walk(project_path):

        # Django
        if "manage.py" in files:
            return "Django"


        # React
        if "package.json" in files:
            return "React"


        for file in files:

            if not file.endswith(".py"):
                continue

            file_path = os.path.join(root, file)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    code = f.read()


                # Flask
                if "from flask" in code or "import flask" in code:
                    return "Flask"


                # FastAPI
                if "from fastapi" in code or "FastAPI(" in code:
                    return "FastAPI"


            except Exception:
                pass


    return project_type

def compare_project_structure(project_path, project_type):

    comparison = []

    if project_type == "Flask":

        required_files = [
            "app.py",
            "README.md",
            "requirements.txt",
            ".gitignore"
        ]

        required_folders = [
            "templates",
            "static",
            "scanner",
            "tests"
        ]

    elif project_type == "React":

        required_files = [
            "package.json",
            "README.md"
        ]

        required_folders = [
            "src",
            "public"
        ]

    else:

        required_files = [
            "main.py",
            "README.md"
        ]

        required_folders = [
            "tests"
        ]

    # Check files
    for file in required_files:

        if os.path.exists(os.path.join(project_path, file)):
            comparison.append({
                "status": "found",
                "text": f"✅ {file}"
            })

        else:
            comparison.append({
                "status": "missing",
                "text": f"❌ {file}"
            })

    # Check folders
    for folder in required_folders:

        if os.path.isdir(os.path.join(project_path, folder)):
            comparison.append({
                "status": "found",
                "text": f"✅ {folder}/"
            })

        else:
            comparison.append({
                "status": "missing",
                "text": f"❌ {folder}/"
            })

    return comparison

def calculate_structure_score(project_path, project_type):

    score = 100

    checks = []

    if project_type == "Flask":

        checks = [
            ("README.md", False),
            ("requirements.txt", False),
            (".gitignore", False),
            ("templates", True),
            ("static", True),
            ("tests", True)
        ]

    else:

        checks = [
            ("README.md", False),
            ("tests", True)
        ]

    for name, is_folder in checks:

        path = os.path.join(project_path, name)

        exists = os.path.isdir(path) if is_folder else os.path.isfile(path)

        if not exists:
            score -= 15

    return max(score, 0)

def scan_project(project_path):
    """
    Scan a Python project and return structured DevDoctor AI stats.
    """

    stats = {
    # File Counts
    "python_files": 0,
    "html_files": 0,
    "css_files": 0,
    "js_files": 0,
    "image_files": 0,
    "folders": 0,

    # Technologies
    "technologies": set(),

    "functions": 0,
    "classes": 0,
    "lines": 0,
    "imports": 0,
    "todos": 0,
    "empty_files": 0,
    "syntax_errors": 0,
    "docstrings": 0,
    "security_issues": 0,
    "average_lines": 0,
    "health_score": 0,

    # Dependency Analysis
    "dependencies": set(),
    "built_in_modules": 0,
    "third_party_modules": 0,

    # Complexity Analysis
    "largest_file": "",
    "largest_file_lines": 0,
    "average_function_length": 0,
    "longest_function": "",
    "longest_function_length": 0,
    "complexity_rating": "Low",

    # File Explorer Analysis
    "file_analysis": [], 

    # Project Structure
    "project_tree": [],
    "project_type": "Python Project",

    # Security Dashboard
    "unsafe_functions": [],
    "security_score": 100,
    "risk_level": "Low",
}
    code_smells = []
    issues = []

    total_function_lines = 0

    # Detect project type first
    stats["project_type"] = detect_project_type(project_path)

    for root, dirs, files in os.walk(project_path):
        stats["folders"] += len(dirs)
       
        for file in files:
            relative_path = os.path.relpath(
                os.path.join(root, file),
                project_path
            )
             
            ext = os.path.splitext(file)[1].lower()

            if ext == ".html":
                stats["html_files"] += 1
                stats["technologies"].add("HTML")

            elif ext == ".css":
                stats["css_files"] += 1
                stats["technologies"].add("CSS")

            elif ext == ".js":
                stats["js_files"] += 1
                stats["technologies"].add("JavaScript")

            elif ext in [".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"]:
                stats["image_files"] += 1

            if not file.endswith(".py"):
                continue

            stats["python_files"] += 1
            file_path = os.path.join(root, file)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    code = f.read()

                    if "from flask" in code or "import flask" in code:
                        stats["technologies"].add("Flask")

                    if "sqlite3" in code:
                        stats["technologies"].add("SQLite")

                    if "bootstrap" in code.lower():
                        stats["technologies"].add("Bootstrap")
                # Detect code smells
                smells = detect_code_smells(code, file)
                code_smells.extend(smells) 

                security_results = scan_security(file, code)

                stats["security_issues"] += len(security_results)

                for issue in security_results:
                    stats["unsafe_functions"].append(issue["title"])   

            except Exception:
                continue

            # -------------------------
            # Line stats
            # -------------------------
            lines = code.splitlines()
            line_count = len(lines)
            stats["lines"] += line_count

            if line_count > stats["largest_file_lines"]:
                stats["largest_file_lines"] = line_count
                stats["largest_file"] = file

            if line_count == 0:
                stats["empty_files"] += 1

            # -------------------------
            # TODO / FIXME
            # -------------------------
            for line in lines:
                text = line.strip().lower()
                if "todo" in text or "fixme" in text:
                    stats["todos"] += 1
                

            # -------------------------
            # AST parsing
            # -------------------------
            try:
                function_count = 0
                class_count = 0
                tree = ast.parse(code)

                for node in ast.walk(tree):

                    # Functions
                    if isinstance(node, ast.FunctionDef):

                        stats["functions"] += 1
                        function_count += 1

                        length = node.end_lineno - node.lineno + 1

                        total_function_lines += length

                        if length > stats["longest_function_length"]:
                           stats["longest_function_length"] = length
                           stats["longest_function"] = node.name

                        if ast.get_docstring(node):
                           stats["docstrings"] += 1

                    elif isinstance(node, ast.AsyncFunctionDef):

                        stats["functions"] += 1
                        function_count += 1

                        length = node.end_lineno - node.lineno + 1

                        total_function_lines += length

                        if length > stats["longest_function_length"]:
                           stats["longest_function_length"] = length
                           stats["longest_function"] = node.name

                        if ast.get_docstring(node):
                            stats["docstrings"] += 1

                    # Classes
                    elif isinstance(node, ast.ClassDef):
                        stats["classes"] += 1
                        class_count += 1

                        if ast.get_docstring(node):
                            stats["docstrings"] += 1

                    # Imports
                    elif isinstance(node, ast.Import):
                        stats["imports"] += len(node.names)

                        for alias in node.names:
                            module = alias.name.split(".")[0]
                            stats["dependencies"].add(module)

                    elif isinstance(node, ast.ImportFrom):
                        stats["imports"] += 1

                        if node.module:
                           module = node.module.split(".")[0]
                           stats["dependencies"].add(module)

                # 👇 ADD THIS HERE (same indentation as the "for" loop)
                stats["file_analysis"].append({
                    "name": file,
                    "lines": line_count,
                    "functions": function_count,
                    "classes": class_count
                })       

            except SyntaxError:
                stats["syntax_errors"] += 1

    # -------------------------
    # Derived stats
    # -------------------------
    if stats["python_files"] > 0:
        stats["average_lines"] = round(
            stats["lines"] / stats["python_files"], 2
        )

    if stats["functions"] > 0:
        stats["average_function_length"] = round(
            total_function_lines / stats["functions"], 2
        )   

    # -------------------------
    # Health Score (v1 logic)
    # -------------------------
    score = 100

    score -= stats["syntax_errors"] * 20
    score -= stats["security_issues"] * 10
    
    score -= stats["todos"] * 2

    # Reduce score for code smells
    for smell in code_smells:

        if smell["severity"] == "High":
           score -= 5

        elif smell["severity"] == "Medium":
           score -= 3

        else:
           score -= 1

    if stats["python_files"] > 0:
        doc_ratio = stats["docstrings"] / max(stats["functions"], 1)
        if doc_ratio < 0.5:
            score -= 10

    stats["health_score"] = max(0, min(100, score))

    stats["security_score"] = max(
    0,
    100 - stats["security_issues"] * 15
    )

    if stats["security_score"] >= 90:
       stats["risk_level"] = "Low"

    elif stats["security_score"] >= 70:
       stats["risk_level"] = "Medium"

    else:
       stats["risk_level"] = "High"

    if stats["average_function_length"] < 20:
        stats["complexity_rating"] = "Low"

    elif stats["average_function_length"] < 40:
          stats["complexity_rating"] = "Medium"

    else:
        stats["complexity_rating"] = "High"

    stats["code_smells"] = code_smells
    stats["smell_count"] = len(code_smells)

    builtin = set(sys.builtin_module_names)

    for module in stats["dependencies"]:
        if module in builtin:
            stats["built_in_modules"] += 1
        else:
            stats["third_party_modules"] += 1
    
    stats["dependency_count"] = len(stats["dependencies"])
    stats["dependencies"] = sorted(stats["dependencies"])

# Build project tree
    stats["project_tree"] = build_project_tree(project_path)

# Recommended structure
    stats["recommended_structure"] = get_recommended_structure(
    stats["project_type"]
)

# AI suggestions
    stats["structure_suggestions"] = get_structure_suggestions(project_path)

# Recommended changes
    stats["structure_changes"] = get_structure_changes(project_path)

# Compare current vs recommended structure
    stats["structure_comparison"] = compare_project_structure(
    project_path,
    stats["project_type"]
)

# Structure score
    stats["structure_score"] = calculate_structure_score(
    project_path,
    stats["project_type"]
)

    return stats