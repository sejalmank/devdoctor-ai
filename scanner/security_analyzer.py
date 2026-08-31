import re

# Patterns to detect security issues
SECURITY_RULES = [
    {
        "title": "Use of eval()",
        "severity": "High",
        "pattern": r"\beval\s*\(",
        "explanation": "eval() executes arbitrary Python code and can lead to Remote Code Execution.",
        "recommendation": "Replace eval() with ast.literal_eval() if parsing literals."
    },
    {
        "title": "Use of exec()",
        "severity": "High",
        "pattern": r"\bexec\s*\(",
        "explanation": "exec() executes dynamic code and is dangerous with untrusted input.",
        "recommendation": "Avoid exec(). Use functions or mappings instead."
    },
    {
        "title": "os.system() Usage",
        "severity": "High",
        "pattern": r"os\.system\s*\(",
        "explanation": "os.system() can allow command injection.",
        "recommendation": "Use subprocess.run() with a list of arguments."
    },
    {
        "title": "shell=True Detected",
        "severity": "High",
        "pattern": r"shell\s*=\s*True",
        "explanation": "shell=True increases the risk of command injection.",
        "recommendation": "Avoid shell=True unless absolutely necessary."
    },
    {
        "title": "pickle.load() Usage",
        "severity": "Medium",
        "pattern": r"pickle\.load\s*\(",
        "explanation": "Loading untrusted pickle files may execute arbitrary code.",
        "recommendation": "Use JSON or validate trusted pickle sources."
    },
    {
        "title": "yaml.load() Usage",
        "severity": "High",
        "pattern": r"yaml\.load\s*\(",
        "explanation": "yaml.load() may deserialize unsafe objects.",
        "recommendation": "Use yaml.safe_load()."
    },
    {
        "title": "Hardcoded Password",
        "severity": "Critical",
        "pattern": r'password\s*=\s*["\'][^"\']+["\']',
        "explanation": "Hardcoded passwords expose sensitive credentials.",
        "recommendation": "Store passwords in environment variables."
    },
    {
        "title": "Possible API Key",
        "severity": "Critical",
        "pattern": r'api[_-]?key\s*=\s*["\'][^"\']+["\']',
        "explanation": "API keys should never be hardcoded.",
        "recommendation": "Use environment variables or a secrets manager."
    },
    {
        "title": "AWS Access Key",
        "severity": "Critical",
        "pattern": r"AKIA[0-9A-Z]{16}",
        "explanation": "AWS Access Key detected in source code.",
        "recommendation": "Move AWS credentials to environment variables."
    },
    {
        "title": "GitHub Token",
        "severity": "Critical",
        "pattern": r"ghp_[A-Za-z0-9]{36}",
        "explanation": "GitHub Personal Access Token detected.",
        "recommendation": "Revoke the token immediately and store it securely."
    },
    {
        "title": "Debug Mode Enabled",
        "severity": "Medium",
        "pattern": r"debug\s*=\s*True",
        "explanation": "Running Flask in debug mode is unsafe for production.",
        "recommendation": "Set debug=False before deployment."
    },
    {
        "title": "Weak MD5 Hash",
        "severity": "Medium",
        "pattern": r"hashlib\.md5\s*\(",
        "explanation": "MD5 is cryptographically broken.",
        "recommendation": "Use SHA-256 or bcrypt instead."
    },
    {
        "title": "Weak SHA1 Hash",
        "severity": "Medium",
        "pattern": r"hashlib\.sha1\s*\(",
        "explanation": "SHA1 is no longer considered secure.",
        "recommendation": "Use SHA-256 or stronger algorithms."
    },
    {
        "title": "subprocess.Popen()",
        "severity": "High",
        "pattern": r"subprocess\.Popen\s*\(",
        "explanation": "Launching processes with user input may be dangerous.",
        "recommendation": "Validate input and avoid shell execution."
    },
    {
        "title": "subprocess.call()",
        "severity": "High",
        "pattern": r"subprocess\.call\s*\(",
        "explanation": "Potential command injection risk.",
        "recommendation": "Use subprocess.run() with argument lists."
    }
]


def scan_security(file_path, code):
    """
    Scan one Python file for security issues.
    Returns a list of issue dictionaries.
    """

    issues = []

    lines = code.splitlines()

    for line_number, line in enumerate(lines, start=1):

        for rule in SECURITY_RULES:

            if re.search(rule["pattern"], line, re.IGNORECASE):

                issues.append({

                    "id": f"{file_path}_{line_number}_{rule['title']}",

                    "title": rule["title"],

                    "severity": rule["severity"],

                    "file": file_path,

                    "line": line_number,

                    "original": line.rstrip(),
                    "code": line.rstrip(),

                    "fixed_code": "",

                    "explanation": rule["explanation"],

                    "recommendation": rule["recommendation"],

                    "category": "Security"

                })

    return issues