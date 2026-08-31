import ast


class CodeSmellVisitor(ast.NodeVisitor):
    def __init__(self):
        self.smells = []

    def visit_FunctionDef(self, node):
        # Long function
        if hasattr(node, "end_lineno"):
            length = node.end_lineno - node.lineno + 1
            if length > 50:
                self.smells.append({
                    "type": "Long Function",
                    "severity": "Medium",
                    "line": node.lineno,
                    "name": node.name,
                    "message": f"Function '{node.name}' contains {length} lines.",
                    "recommendation": "Split the function into smaller helper functions."
                })

        # Too many parameters
        if len(node.args.args) > 5:
            self.smells.append({
                "type": "Too Many Parameters",
                "severity": "Low",
                "line": node.lineno,
                "name": node.name,
                "message": f"Function '{node.name}' has {len(node.args.args)} parameters.",
                "recommendation": "Reduce the number of parameters or use a configuration object."
            })

        # Missing docstring
        if ast.get_docstring(node) is None:
            self.smells.append({
                "type": "Missing Docstring",
                "severity": "Low",
                "line": node.lineno,
                "name": node.name,
                "message": f"Function '{node.name}' has no docstring.",
                "recommendation": "Add a descriptive docstring."
            })

        self.generic_visit(node)

    def visit_ClassDef(self, node):
        if hasattr(node, "end_lineno"):
            length = node.end_lineno - node.lineno + 1

            if length > 300:
                self.smells.append({
                    "type": "Large Class",
                    "severity": "Medium",
                    "line": node.lineno,
                    "name": node.name,
                    "message": f"Class '{node.name}' contains {length} lines.",
                    "recommendation": "Split the class into smaller classes."
                })

        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        if node.type is None:
            self.smells.append({
                "type": "Bare Except",
                "severity": "High",
                "line": node.lineno,
                "name": "",
                "message": "Bare 'except:' detected.",
                "recommendation": "Catch specific exceptions instead."
            })

        self.generic_visit(node)


def detect_code_smells(code, filename="Unknown"):
    """
    Analyze Python code and return detected code smells.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []

    visitor = CodeSmellVisitor()
    visitor.visit(tree)

    for smell in visitor.smells:
        smell["file"] = filename

    return visitor.smells