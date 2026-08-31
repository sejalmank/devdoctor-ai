import ast
import re

def fix_code(code: str):
    """
    DevDoctor AI Auto Fix Engine (v2)
    Returns fully corrected code (safe transformations + structure preserved)
    """

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return "# ERROR: Code has syntax errors, cannot auto-fix safely."

    lines = code.split("\n")
    fixed_lines = []

    unsafe_patterns = {
    "eval(": "# SECURITY FIX: Replace eval() with ast.literal_eval()",
    "exec(": "# SECURITY FIX: Avoid exec(). Use normal functions instead.",
    "os.system(": "# SECURITY FIX: Use subprocess.run([...], shell=False)",
    "subprocess.call(": "# SECURITY FIX: Use subprocess.run() with shell=False",
    "pickle.load(": "# SECURITY FIX: Avoid loading untrusted pickle files.",
    "yaml.load(": "# SECURITY FIX: Use yaml.safe_load()",
}

    removed_imports = set()

    # -----------------------------
    # 1. Detect unused imports (basic heuristic)
    # -----------------------------
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                if name not in code.replace("import ", ""):
                    removed_imports.add(name)

        if isinstance(node, ast.ImportFrom):
            module = node.module
            if module and module not in code:
                removed_imports.add(module)

    # -----------------------------
    # 2. Fix code line by line
    # -----------------------------
    for line in lines:

        stripped = line.strip()

        # Handle unsafe patterns with explanation replacement
        replaced = False
        for pattern, message in unsafe_patterns.items():
            if pattern in line:
                fixed_lines.append(message)
                replaced = True
                break

        if replaced:
            continue

        # Remove unused imports
        skip = False
        for imp in removed_imports:
            if f"import {imp}" in line:
                skip = True
        if skip:
            continue


        # Detect hardcoded password
        if re.search(r'password\s*=\s*["\'].*["\']', stripped, re.IGNORECASE):
            fixed_lines.append("# SECURITY FIX: Move password to environment variable")
            continue

        # Detect API Key
        if re.search(r'api[_-]?key\s*=\s*["\'].*["\']', stripped, re.IGNORECASE):
           fixed_lines.append("# SECURITY FIX: Store API key in environment variable")
           continue

        fixed_lines.append(line)

    # -----------------------------
    # 3. Add AI safety header
    # -----------------------------
    header = [
        "# ====================================",
        "#  DEVDOCTOR AI - AUTO FIXED CODE",
        "#  Version: v2 (Safe Refactored Output)",
        "# ====================================\n"
    ]

    return "\n".join(header + fixed_lines)