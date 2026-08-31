import ast


def analyze_quality(filename, code):
    """
    Calculate quality metrics for a Python file.
    """

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "file": filename,
            "overall": 20,
            "maintainability": 20,
            "security": 20,
            "complexity": 20,
            "readability": 20
        }

    functions = 0
    classes = 0
    imports = 0
    docstrings = 0
    long_functions = 0

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            functions += 1

            if ast.get_docstring(node):
                docstrings += 1

            if hasattr(node, "end_lineno"):

                if node.end_lineno - node.lineno > 40:
                    long_functions += 1

        elif isinstance(node, ast.ClassDef):

            classes += 1

        elif isinstance(node, (ast.Import, ast.ImportFrom)):

            imports += 1

    # --------------------
    # Maintainability
    # --------------------

    maintainability = 100

    maintainability -= long_functions * 8

    if functions:

        maintainability += int((docstrings/functions)*10)

    maintainability = max(0, min(100, maintainability))

    # --------------------
    # Complexity
    # --------------------

    complexity = 100 - (functions * 2)

    complexity = max(40, complexity)

    # --------------------
    # Security
    # --------------------

    security = 100

    if "eval(" in code:
        security -= 25

    if "exec(" in code:
        security -= 25

    if "os.system(" in code:
        security -= 20

    security = max(0, security)

    # --------------------
    # Readability
    # --------------------

    readability = 100

    if len(code.splitlines()) > 500:
        readability -= 20

    readability -= long_functions * 5

    readability = max(0, readability)

    overall = int(
        (
            maintainability +
            complexity +
            security +
            readability
        ) / 4
    )

    return {

        "file": filename,

        "overall": overall,

        "maintainability": maintainability,

        "complexity": complexity,

        "security": security,

        "readability": readability

    }