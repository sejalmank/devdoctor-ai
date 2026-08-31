import ast
import re

def detect_issues(file_path, code):
    """
    Detect issues in a single Python file.
    Returns a list of issue dictionaries.
    """

    issues = []

    try:
        tree = ast.parse(code)
    except SyntaxError:
        issues.append({
            "title": "Syntax Error",
            "severity": "Critical",
            "file": file_path,
            "line": "-",
            "original": code,
            "fixed_code": code,
            "explanation": "This file contains syntax errors and could not be parsed."
        })
        return issues

    # -------------------------
    # Unused TODO/FIXME
    # -------------------------
    for line_no, line in enumerate(code.splitlines(), start=1):

        text = line.lower()

        if "todo" in text or "fixme" in text:

            issues.append({

                "title": "TODO Comment",

                "severity": "High",

                "file": file_path,

                "line": line_no,

                "original": line,

                "fixed_code": line,

                "explanation": "Pending TODO/FIXME found."

            })

           # -------------------------
           # Security Issues
           # -------------------------

            if "eval(" in line:

               issues.append({

                     "title": "Unsafe eval()",

                     "severity": "Critical",

                     "file": file_path,

                     "line": line_no,

                     "original": line,

                     "fixed_code": "Use ast.literal_eval() instead.",

                     "explanation": "eval() can execute arbitrary code."

                 })

            if "exec(" in line:

                issues.append({

                    "title": "Unsafe exec()",

                    "severity": "Critical",

                    "file": file_path,

                    "line": line_no,

                    "original": line,

                    "fixed_code": "Avoid exec().",

                    "explanation": "exec() executes arbitrary Python code."

                 })

            if "os.system(" in line:

                issues.append({

                    "title": "os.system() detected",

                    "severity": "Critical",

                    "file": file_path,

                    "line": line_no,

                    "original": line,

                    "fixed_code": "Use subprocess.run(shell=False).",

                    "explanation": "os.system() may allow command injection."

                 })

            if re.search(r'password\s*=\s*["\'].*["\']', line, re.IGNORECASE):

               issues.append({

                    "title": "Hardcoded Password",

                    "severity": "Critical",

                    "file": file_path,

                    "line": line_no,

                    "original": line,

                    "fixed_code": "Move password to environment variable.",

                    "explanation": "Hardcoded passwords are insecure."

                })

            if line.strip() == "except:":

               issues.append({

                    "title": "Bare Except Block",

                    "severity": "High",

                    "file": file_path,

                    "line": line_no,

                    "original": line,

                    "fixed_code": "except Exception as e:",

                    "explanation": "Avoid using bare except."

                })

            if len(line) > 100:

               issues.append({

                    "title": "Long Line",

                    "severity": "Low",

                    "file": file_path,

                    "line": line_no,

                    "original": line,

                    "fixed_code": "Break the line into smaller parts.",

                    "explanation": "Line exceeds 100 characters."

                 }) 

    # -------------------------
    # AST Checks
    # -------------------------

    for node in ast.walk(tree):

        # Missing function docstring
        if isinstance(node, ast.FunctionDef):

            if ast.get_docstring(node) is None:

                issues.append({

                    "title": "Missing Docstring",

                    "severity": "High",

                    "file": file_path,

                    "line": node.lineno,

                    "original": f"def {node.name}(...)",

                    "fixed_code": f'"""Add function description."""',

                    "explanation": "Function has no docstring."

                })

        # Long function
        if isinstance(node, ast.FunctionDef):

            if hasattr(node, "end_lineno"):

                length = node.end_lineno - node.lineno

                if length > 50:

                    issues.append({

                        "title": "Long Function",

                        "severity": "Medium",

                        "file": file_path,

                        "line": node.lineno,

                        "original": f"{node.name}()",

                        "fixed_code": "Split into smaller functions.",

                        "explanation": f"Function has {length} lines."

                    })

    return issues