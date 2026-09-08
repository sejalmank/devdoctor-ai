DevDoctor AI 🩺

DevDoctor AI is a web-based Python project analyzer that helps
developers inspect a complete project from a ZIP file, understand its
structure, detect code and security issues, measure code quality, and
generate automated improvement suggestions.

The project is built with Python + Flask and provides a modern
browser-based analysis dashboard.

✨ What DevDoctor AI Does

DevDoctor AI lets you upload a Python project as a .zip file and
automatically analyzes it.

Main workflow

Upload ZIP
   ↓
Extract Project
   ↓
Detect Project / Framework
   ↓
Analyze Project Structure
   ↓
Scan Python Code
   ↓
Check Security Issues
   ↓
Analyze Code Quality
   ↓
Calculate Health Score
   ↓
Generate Summary & Badges
   ↓
Show Issues + Suggested Fixes
   ↓
Generate Fixed Code / Project Structure

🚀 Features

📦 ZIP Project Analyzer

Accepts ZIP project uploads.

Extracts the uploaded project automatically.

Scans Python files across the project.

Builds a visual project file tree.

🌳 Project Structure Validation

DevDoctor AI checks whether a project contains recommended files and
folders.

The application currently supports structure detection for:

Flask

Django

FastAPI

Generic Python projects

It can identify missing items such as:

README.md
requirements.txt
.gitignore
templates/
static/
tests/

and framework-specific folders such as:

routers/
models/
schemas/

for FastAPI projects.

🔍 Python Code Scanning

The scanner collects project statistics including:

Number of Python files

Functions

Classes

Lines of code

Imports

TODO/FIXME comments

Empty Python files

Syntax errors

Docstrings

Average lines per file

🛡️ Security Analysis

DevDoctor AI checks Python source code for potentially unsafe patterns,
including:

eval()

exec()

os.system()

shell=True

pickle.load()

yaml.load()

Hardcoded passwords

Possible API keys

AWS access keys

GitHub tokens

Debug mode

Weak MD5/SHA1 hashing

Risky subprocess usage

Detected issues are assigned severity levels such as:

Critical
High
Medium
Low

📊 Code Quality Analysis

Each Python file can be evaluated for:

Overall quality

Maintainability

Complexity

Security

Readability

Function documentation

Long functions

❤️ Project Health Score

The application calculates a project health score using detected project
characteristics such as:

Classes

Functions

Syntax errors

Empty files

TODO/FIXME comments

The score is displayed in the analysis dashboard.

🤖 Automated Summary

DevDoctor AI generates a report containing:

Project strengths

Weaknesses

Recommendations

Examples include recommendations to improve documentation, refactor long
functions, and remove unfinished TODO items.

🛠️ Auto-Fix Engine

The project contains an automated code-fixing engine that can:

Parse Python code with AST

Detect certain unsafe patterns

Flag safer alternatives

Remove some unused imports using a basic heuristic

Identify hardcoded passwords/API keys

Generate an auto-fixed version of supported code

Auto-fix output should always be reviewed by a developer before being
used in production.

🔄 Diff Generation

When an issue has a generated fix, DevDoctor AI can create a difference
between:

Original Code
      ↓
Fixed Code
      ↓
Generated Diff

🏗️ Architecture Analysis

The project includes architecture-advisor functionality for analyzing
the uploaded project structure and producing an architecture score.

📥 Structure Fixing & ZIP Creation

The project contains modules for:

Generating missing project structure

Creating a downloadable ZIP of generated/fixed project content

🖥️ Application Pages

The Flask application currently includes these main templates:

templates/
├── index.html
├── loading.html
├── result.html
├── structure_result.html
└── structure_fixed.html

Home Page

The home page is where the user uploads a ZIP project and starts an
analysis.

Analysis Result

The result page displays information such as:

Health score

Project statistics

Security findings

Code quality

Architecture information

Detected issues

AI-style summary

Fixed code

Project structure

Structure Validation

A separate structure-analysis page shows:

Detected backend/framework

Current project structure

Recommended structure

Missing files/folders

Structure score

Explanations and suggested fixes

📁 Project Structure

The important application source is organized approximately as follows:

DevDoctor-AI/
│
├── analyzer/
│
├── scanner/
│   ├── ai_explainer.py
│   ├── ai_fixer.py
│   ├── ai_summary.py
│   ├── architecture_advisor.py
│   ├── badge_engine.py
│   ├── code_quality.py
│   ├── code_smells.py
│   ├── diff_engine.py
│   ├── extractor.py
│   ├── health.py
│   ├── issue_detector.py
│   ├── scanner.py
│   ├── security_analyzer.py
│   ├── structure_analyzer.py
│   ├── structure_checker.py
│   ├── structure_fixer.py
│   └── zip_creator.py
│
├── static/
│   ├── js/
│   ├── loading.css
│   ├── result.css
│   └── static.css
│
├── templates/
│   ├── index.html
│   ├── loading.html
│   ├── result.html
│   ├── structure_result.html
│   └── structure_fixed.html
│
├── uploads/
├── extracted/
├── reports/
│
├── app.py
├── config.py
├── requirements.txt
└── README.md

venv/, generated extraction folders, uploaded ZIPs, cache files, and
other runtime artifacts should generally not be committed to GitHub.

⚙️ Technologies Used

Technology   Purpose

Python       Backend and analysis engine
Flask        Web framework
Jinja2       Dynamic HTML rendering
Python AST   Python source-code analysis
HTML5        Application interface
CSS3         Styling and responsive UI
JavaScript   Client-side interactions
Git          Version control
GitHub       Repository hosting

📦 Python Dependencies

The uploaded project currently contains these main dependencies:

Flask==3.1.3
Jinja2==3.1.6
MarkupSafe==3.0.3
Werkzeug==3.1.8
click==8.4.2
blinker==1.9.0
itsdangerous==2.2.0
requests==2.34.2
urllib3==2.7.0
certifi==2026.6.17
charset-normalizer==3.4.7
idna==3.18
colorama==0.4.6

Install them with:

pip install -r requirements.txt

💻 Installation

1. Clone the repository

git clone https://github.com/sejalmank/DevDoctor-AI.git
cd DevDoctor-AI

2. Create a virtual environment

On Windows:

python -m venv venv

Activate it:

venv\Scripts\activate

On macOS/Linux:

python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Start the Flask application

python app.py

Then open:

http://127.0.0.1:5000

🔎 How to Use

Step 1 --- Upload a Project

Open DevDoctor AI and select a Python project ZIP file.

Step 2 --- Start Analysis

The application extracts the project and scans its contents.

Step 3 --- Review Project Structure

DevDoctor AI detects the project type/framework and compares the project
with the recommended structure.

Step 4 --- Review Code Analysis

Check:

Health score

Code statistics

Security findings

Quality reports

Architecture analysis

Detected issues

Step 5 --- Review Fixes

For supported issues, the application generates suggested fixed code and
diffs.

Step 6 --- Improve the Project

Use the recommendations and structure-fixing workflow to improve the
project.

🧪 Example Supported Flask Structure

A recommended Flask project can look like:

project/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── scanner/
├── templates/
├── static/
└── tests/

🧪 Example Django Structure

project/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
├── static/
└── app/

⚡ Example FastAPI Structure

project/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── routers/
├── models/
└── schemas/

🧠 Why DevDoctor AI?

Large projects can contain hundreds of files, making it difficult to
manually find structural problems, security risks, and maintainability
issues.

DevDoctor AI brings several checks together into one workflow:

Structure
   +
Code Quality
   +
Security
   +
Architecture
   +
Automated Suggestions
   =
Project Health Report

The goal is to make project diagnostics easier for students,
beginners, and developers.

🔐 Security Note

DevDoctor AI is a static-analysis and developer-assistance tool. Its
security checks are based on patterns and heuristics and do not
guarantee that a project is completely secure.

Always manually review:

Credentials

Authentication

Authorization

User input

Dependencies

Database queries

Deployment configuration

Generated fixes

Never upload real secrets, production credentials, API keys, or private
certificates to an analysis environment unless the environment is
explicitly designed and secured for that purpose.

⚠️ Auto-Fix Disclaimer

Automatically generated code can be incomplete or incorrect.

Always:

Review the generated code.

Run your tests.

Run a linter/static analyzer.

Check application behavior.

Review security implications.

before deploying changes to production.

🔮 Future Improvements

Planned improvements for DevDoctor AI include:

More advanced AI-powered code explanations

Improved automatic code fixing

Complete missing-file generation

Download fixed projects as ZIP

More framework support

Advanced security analysis

Better architecture recommendations

Project-to-project comparison

More detailed reports

Automated testing integration

Deployment-ready project diagnostics

📌 Development Status

DevDoctor AI is under active development.

The current repository contains the core Flask application, project
scanner, structure validation, security checks, quality analysis, issue
detection, automated fixing, reporting, and related UI components.

👩‍💻 Author

Sejal Mankar

GitHub: https://github.com/sejalmank
