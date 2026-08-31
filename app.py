import os
import shutil
import zipfile
import time
import json
from datetime import datetime

from flask import Flask, render_template, request, send_file
from config import UPLOAD_FOLDER, EXTRACT_FOLDER, SECRET_KEY

from scanner.scanner import scan_project
from scanner.badge_engine import generate_badges
from scanner.ai_fixer import fix_code
from scanner.issue_detector import detect_issues
from scanner.ai_summary import generate_summary
from scanner.code_quality import analyze_quality
from scanner.diff_engine import generate_diff
from scanner.security_analyzer import scan_security
from scanner.architecture_advisor import analyze_structure
from scanner.structure_checker import compare_project_structure
from scanner.structure_analyzer import analyze_uploaded_structure
from scanner.ai_explainer import generate_structure_explanation
from scanner.structure_fixer import generate_missing_structure
from scanner.zip_creator import create_zip
from scanner.structure_checker import detect_framework

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY

current_project = {
    "extract_path": None,
    "missing_structure": [],
    "framework": None,
    "zip_path": None
}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXTRACT_FOLDER, exist_ok=True)

REPORT_FOLDER = "reports"

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


def save_original_report(data):

    file_path = os.path.join(
        REPORT_FOLDER,
        "before_fix.json"
    )


    with open(
        file_path,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


    return file_path

def get_recommended_structure(framework):

    if framework == "django":
        return [
            "manage.py",
            "requirements.txt",
            "README.md",
            "project/",
            "app/",
            "templates/",
            "static/",
            "media/"
        ]

    elif framework == "flask":
        return [
            "app.py",
            "requirements.txt",
            "README.md",
            "templates/",
            "static/",
            "models.py",
            "routes.py"
        ]

    elif framework == "fastapi":
        return [
            "main.py",
            "requirements.txt",
            "README.md",
            "app/",
            "routers/",
            "models/",
            "schemas/"
        ]

    else:
        return [
            "main.py",
            "requirements.txt",
            "README.md",
            "src/",
            "tests/"
        ]


# -----------------------------
# HEALTH SCORE ENGINE
# -----------------------------
def calculate_health_score(stats):

    score = 100

    score -= stats["classes"] * 2
    score -= stats["functions"] // 10
    score -= stats["syntax_errors"] * 10
    score -= stats["empty_files"] * 3
    score -= stats["todos"]

    return max(score, 0)


# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")
    

def build_project_tree(extract_path):

    tree = []

    for root, dirs, files in os.walk(extract_path):

        level = root.replace(extract_path, "").count(os.sep)

        folder_name = os.path.basename(root)

        tree.append({
            "type": "folder",
            "name": folder_name,
            "level": level
        })

        for file in files:

            tree.append({
                "type": "file",
                "name": file,
                "level": level + 1
            })

    return tree

# -----------------------------
# UPLOAD + ANALYZE PROJECT
# -----------------------------
@app.route("/upload", methods=["POST"])
def upload_file():

    file = request.files["file"]

    action = request.form.get("action", "analyze")

    # Check if a file was selected
    if file.filename == "":
       return render_template(
        "index.html",
        error="Please select a ZIP file."
    )

    # Check file extension
    if not file.filename.lower().endswith(".zip"):
        return render_template(
        "index.html",
        error="❌ Only ZIP files are allowed."
    )
    
    # Start timer
    start_time = time.time()

    # -----------------------------
    # 1. FILE CHECK
    # -----------------------------
    if "file" not in request.files:
        return "No file uploaded."

    file = request.files["file"]

    if file.filename == "":
        return render_template("index.html", error="Please select a file.")

    if not file.filename.lower().endswith(".zip"):
        return render_template(
        "index.html",
        error="❌ Only ZIP files are allowed."
    )

    if file.filename == "":
        return "Please select a ZIP file."

    if not file.filename.lower().endswith(".zip"):
        return "Only ZIP files are allowed."

    # -----------------------------
    # 2. SAVE ZIP
    # -----------------------------
    zip_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(zip_path)

    # -----------------------------
    # 3. EXTRACT PROJECT
    # -----------------------------
    project_name = os.path.splitext(file.filename)[0]
    extract_path = os.path.join(EXTRACT_FOLDER, project_name)

    if os.path.exists(extract_path):
        shutil.rmtree(extract_path)

    try:
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(extract_path)

    except zipfile.BadZipFile:
        return "Invalid ZIP file."

    # -----------------------------
    # 4. SCAN PROJECT
    # -----------------------------
    stats = scan_project(extract_path)

    stats["project_tree"] = build_project_tree(extract_path)

    health_score = calculate_health_score(stats)

    framework = detect_framework(extract_path)

    structure_analysis = analyze_uploaded_structure(extract_path)

    # -----------------------------
    # 5. PROJECT STRUCTURE
    # -----------------------------

    structure_comparison, extra_files, structure_score = compare_project_structure(
        extract_path,
        framework
    )

    missing_structure = [
    item["name"]
    for item in structure_comparison
    if not item["exists"]
    ]

    current_project["extract_path"] = extract_path
    current_project["missing_structure"] = missing_structure
    current_project["framework"] = framework

    print("Framework:", framework)
    print("Comparison:", structure_comparison)
    print("Extra Files:", extra_files)

    # If user selected structure-only analysis
    if action == "structure":
      return render_template(
        "structure_result.html",
        project_name=project_name,
        missing_structure=missing_structure,
        structure_comparison=structure_comparison,
        structure_score=structure_score,
        framework=framework,
        stats=stats
    )

    save_original_report({
    "framework": framework,
    "missing_structure": missing_structure,
    "health_score": health_score
})

    structure_explanations = generate_structure_explanation(
    framework,
    missing_structure
)

    total_items = len(structure_comparison)
    found_items = total_items - len(missing_structure)

    if total_items > 0:
       structure_score = round((found_items / total_items) * 100)
    else:
       structure_score = 0

    architecture, architecture_score = analyze_structure(extract_path)
    stats["security_results"] = []
    quality_reports = []

    for root, _, files in os.walk(extract_path):

        for f in files:

            if not f.endswith(".py"):
                continue

            file_path = os.path.join(root, f)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as file_obj:
                    code = file_obj.read()

                quality_reports.append(
                    analyze_quality(f, code)
                )

                stats["security_results"].extend(
                    scan_security(f, code)
                )

            except Exception as e:
                print("Quality Analysis Error:", e)

    # -----------------------------
    # 5. HEALTH SCORE
    # -----------------------------
    health_score = calculate_health_score(stats)
    stats["health_score"] = health_score

    # -----------------------------
    # 6. BADGES
    # -----------------------------
    badges = generate_badges(stats)

    # -----------------------------
    # AI SUMMARY
    # -----------------------------
    summary = generate_summary(stats)
    

    # -----------------------------
    # 7. AUTO FIX ENGINE (FULL PROJECT)
    # -----------------------------
    all_fixed_files = {}

    for root, _, files in os.walk(extract_path):
        for f in files:

            if not f.endswith(".py"):
                continue

            file_path = os.path.join(root, f)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as file_obj:
                    code = file_obj.read()

                fixed_code = fix_code(code)

                all_fixed_files[f] = fixed_code

            except Exception as e:
                print("Error fixing file:", f, e)

    # -----------------------------
    # 8. DETECT REAL ISSUES
    # -----------------------------
    issues = []

    for root, _, files in os.walk(extract_path):

        for f in files:

            if not f.endswith(".py"):
                continue

            file_path = os.path.join(root, f)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as file_obj:
                    code = file_obj.read()

                # Detect issues
                file_issues = detect_issues(f, code)

                # Add AI fixed code
                for issue in file_issues:
                    fixed = fix_code(code)

                    issue["fixed_code"] = fixed
                    issue["diff"] = generate_diff(code, fixed)
                issues.extend(file_issues)

            except Exception as e:
                print("Issue detector error:", e)

    scan_date = datetime.now().strftime("%d %B %Y")
    analysis_time = f"{time.time() - start_time:.2f} Seconds"
    
    # -----------------------------
    # ISSUE SUMMARY
    # -----------------------------
    critical_count = sum(1 for i in issues if i.get("severity", "").lower() == "critical")
    high_count = sum(1 for i in issues if i.get("severity", "").lower() == "high")
    medium_count = sum(1 for i in issues if i.get("severity", "").lower() == "medium")
    low_count = sum(1 for i in issues if i.get("severity", "").lower() == "low")

    documentation_score = min(stats["docstrings"] * 10, 100)
    return render_template(
        "result.html",
        project_name=project_name,
        stats=stats,
        health_score=health_score,
        badges=badges,
        summary=summary,
        architecture=architecture,
        issues=issues,
        fixed_files=all_fixed_files,
        quality_reports=quality_reports,
        critical_count=critical_count,
        high_count=high_count,
        medium_count=medium_count,
        low_count=low_count,
        scan_date=scan_date,
        analysis_time=analysis_time,
        architecture_score=architecture_score,
        framework=framework,
        missing_structure=missing_structure,
        structure_comparison=structure_comparison,
        structure_analysis=structure_analysis,
        structure_score=structure_score,
        extra_files=extra_files,
    )


# -----------------------------
# FIX MISSING PROJECT STRUCTURE
# -----------------------------

@app.route("/fix_structure", methods=["POST"])
def fix_structure():

    extract_path = current_project["extract_path"]
    missing_structure = current_project["missing_structure"]
    framework = current_project["framework"]

    if not extract_path:
        return "No project available to fix."

    created = generate_missing_structure(
        extract_path,
        missing_structure,
        framework
    )

    zip_path = create_zip(
        extract_path
    )

    current_project["zip_path"] = zip_path

    return render_template(
        "structure_fixed.html",
        created=created
    )


# -----------------------------
# DOWNLOAD FIXED PROJECT
# -----------------------------

@app.route("/download_fixed")
def download_fixed():

    zip_path = current_project.get("zip_path")

    if not zip_path or not os.path.exists(zip_path):
        return "Fixed project is not available."

    return send_file(
        zip_path,
        as_attachment=True
    )


# -----------------------------
# LOADING PAGE
# -----------------------------

@app.route("/loading")
def loading():

    return render_template("loading.html")


# -----------------------------
# RUN APP
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)

