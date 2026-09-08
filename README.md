<div align="center">

# 🩺 DevDoctor AI

**AI-assisted Python project analyzer for code quality, security, architecture, and project health — all from a ZIP upload.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](#license)
[![Status](https://img.shields.io/badge/Status-Active%20Development-yellow)](#roadmap)

[Overview](#-overview) • [Features](#-features) • [How It Works](#-how-it-works) • [Tech Stack](#-tech-stack) • [Getting Started](#-getting-started) • [Health Score](#-how-the-health-score-is-calculated) • [Roadmap](#-roadmap)

</div>

---

## 📖 Overview

**DevDoctor AI** is a self-contained Flask web app that performs a full static-analysis "diagnostic" on any Python project. Upload a `.zip` of your codebase, and DevDoctor AI extracts it, walks every file with Python's own `ast` module, and returns a structured report covering:

- Code quality and complexity
- Security vulnerabilities (with fix suggestions)
- Architecture and recommended-structure compliance (Flask / Django / FastAPI aware)
- An overall project **Health Score**

No third-party linting service or external API — the entire analysis pipeline (AST parsing, security rule engine, code-smell detection, structure comparison, and the auto-fix generator) is implemented from scratch in Python.

> Built to answer one question fast: *"Is this codebase actually production-ready, or does it just look that way?"*

---

## ✨ Features

### 🔍 Static Code Analysis (AST-based)
- Parses every `.py` file with Python's built-in `ast` module (not regex guesswork) to count functions, classes, imports, and dependencies
- Tracks docstring coverage, longest function, largest file, and total lines of code
- Flags syntax errors safely (a broken file never crashes the scan)

### 🛡️ Security Scanner
- 15+ built-in vulnerability rules, each with a severity rating and a concrete fix recommendation:

  | Category | Examples Detected |
  |---|---|
  | Code execution risk | `eval()`, `exec()`, `os.system()`, `shell=True` |
  | Unsafe deserialization | `pickle.load()`, `yaml.load()` |
  | Hardcoded secrets | Passwords, API keys, AWS keys, GitHub tokens |
  | Weak cryptography | MD5 / SHA1 hashing |
  | Insecure config | `debug=True` in production |
  | Process handling | `subprocess.Popen()` / `subprocess.call()` |

### 🧹 Code Smell Detection
- AST-based checks (via a custom `NodeVisitor`) for:
  - Long functions (>50 lines)
  - Functions with too many parameters (>5)
  - Missing docstrings on functions/classes
  - Bare `except:` blocks
  - Oversized classes (>300 lines)

### 🏗️ Architecture & Structure Advisor
- Auto-detects the project's framework (**Flask**, **Django**, or **FastAPI**) from file signatures
- Compares the uploaded structure against the recommended layout for that framework
- Highlights missing conventional files/folders (e.g. `models.py`, `routes.py`, `templates/`)
- Can **auto-generate the missing structure** and package the corrected project into a downloadable fixed ZIP

### 🩹 Auto-Fix Engine
- Rewrites unsafe patterns (`eval`, `exec`, `os.system`, etc.) with safer alternatives and inline explanations
- Detects likely-unused imports
- Generates a before/after diff for every flagged issue

### 🤖 AI-Style Executive Summary
- Synthesizes raw scan stats into a plain-language **Strengths / Weaknesses / Recommendations** summary
- Awards achievement badges (e.g. *Secure Coder*, *Syntax Master*, *Documentation Hero*) based on scan results

### 📊 Health Score
- A single 0–100 score that summarizes overall project health (see [formula](#-how-the-health-score-is-calculated) below)

### 📦 Reports
- Every scan is written to `reports/before_fix.json` for auditability
- Structure-only mode available for a fast compliance check without a full code scan

---

## ⚙️ How It Works

```
1. Upload .zip  ──►  2. Extract & validate  ──►  3. Walk project (AST parse each .py file)
                                                          │
        ┌─────────────────────────────────────────────────┤
        ▼                         ▼                        ▼
  Security Scanner        Code Smell Detector      Architecture Advisor
  (regex rule engine)     (ast.NodeVisitor)         (structure comparison)
        │                         │                        │
        └─────────────────────────┴────────────────────────┘
                                   ▼
                     4. Aggregate stats → Health Score
                                   ▼
                5. AI Summary + Badges + Auto-Fix suggestions
                                   ▼
                   6. Render full diagnostic report (or
                      download an auto-corrected project ZIP)
```

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask 3.1 |
| Analysis Engine | Python `ast` module, `re` (regex rule engine) |
| Templating | Jinja2 |
| Frontend | Vanilla HTML / CSS / JavaScript |
| Data | JSON report snapshots (`reports/before_fix.json`) |

**Core dependencies** (`requirements.txt`): `Flask`, `Werkzeug`, `Jinja2`, `MarkupSafe`, `click`, `itsdangerous`, `blinker`, `requests`.

---

## 📁 Project Structure

```
devdoctor-ai/
├── app.py                      # Flask entrypoint & orchestration
├── config.py                   # Paths & secret key config
├── requirements.txt
├── scanner/
│   ├── scanner.py              # Core project walker (AST parsing, stats, tech detection)
│   ├── security_analyzer.py    # 15+ rule vulnerability scanner
│   ├── code_smells.py          # AST NodeVisitor for code smells
│   ├── issue_detector.py       # Syntax errors, TODOs, aggregated issues
│   ├── code_quality.py         # Per-file quality scoring
│   ├── architecture_advisor.py # Architecture score & recommendations
│   ├── structure_checker.py    # Framework detection + required-file comparison
│   ├── structure_analyzer.py   # Uploaded structure breakdown
│   ├── structure_fixer.py      # Generates missing files/folders
│   ├── ai_fixer.py             # Auto-fix / safe rewrite engine
│   ├── ai_summary.py           # Strengths/weaknesses/recommendations
│   ├── ai_explainer.py         # Human-readable "why this matters" text
│   ├── badge_engine.py         # Achievement badge logic
│   ├── diff_engine.py          # Before/after fix diffs
│   └── zip_creator.py          # Packages corrected project for download
├── templates/                  # index, loading, result, structure pages
└── static/                     # CSS/JS for the UI
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/sejalmank/devdoctor-ai.git
cd devdoctor-ai

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Then open **http://127.0.0.1:5000** and upload a `.zip` of any Python project to see the full diagnostic report.

---

## 🧮 How the Health Score Is Calculated

DevDoctor AI starts every project at a baseline of **100** and applies weighted deductions:

```python
score  = 100
score -= classes         * 2     # more classes = more surface area to maintain
score -= functions       // 10   # complexity penalty scales with function count
score -= syntax_errors   * 10    # heavily penalized — breaks parsing entirely
score -= empty_files     * 3
score -= todos           * 1
score  = max(score, 0)
```

A separate **Architecture Score** (also out of 100) deducts points independently for missing conventional files, e.g. `-10` for no `README.md`, `-8` for no `requirements.txt`, scaling with how many recommended structural elements are missing for the detected framework.

---

## 🗺️ Roadmap

- [ ] Wire in `analyzer/` module (experimental AI-engine + report generator, not yet integrated into the main pipeline)
- [ ] Replace in-memory `current_project` global state with per-session storage
- [ ] Add automated tests (pytest) for the scanner and security rule engine
- [ ] Multi-language support beyond Python
- [ ] Optional integration with real linters (`bandit`, `pylint`) alongside the custom rule engine
- [ ] Dockerize for one-command deployment
- [ ] Persist scan history to a database instead of a single JSON snapshot

---

## ⚠️ Known Limitations

- Project state (`current_project`) is currently held in a single global dict — fine for local/demo use, not safe for concurrent multi-user deployment yet
- The auto-fix engine performs safe, pattern-based rewrites; it is not a full refactoring tool
- Security rules are regex-based, so they catch common patterns but aren't a replacement for a dedicated SAST tool in production pipelines

*(Documenting known limitations honestly rather than hiding them — this project is a working prototype, and the roadmap above reflects the next real steps.)*

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the [issues page](https://github.com/sejalmank/devdoctor-ai/issues) or open a PR.

## 📄 License

This project is licensed under the MIT License.

## 👩‍💻 Author

**Sejal Mankar**
GitHub: [@sejalmank](https://github.com/sejalmank)

---

<div align="center">
<sub>Built to make "is my code actually good?" a 5-second question instead of a code-review meeting.</sub>
</div>
