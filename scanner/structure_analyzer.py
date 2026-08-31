import os


def analyze_uploaded_structure(project_path):
    
    """
    Analyze uploaded ZIP structure and suggest improvements.
    """

    score = 100

    issues = []

    suggested = {
        "root": [],
        "templates": [],
        "static/css": [],
        "static/js": [],
        "static/images": [],
        "others": []
    }

    image_ext = (
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".webp",
        ".ico"
    )

    for root, dirs, files in os.walk(project_path):

        # Relative folder
        rel = os.path.relpath(root, project_path)

        # Files present directly in project root
        if rel == ".":

            for file in files:

                ext = os.path.splitext(file)[1].lower()

                # Python files stay in root
                if ext == ".py":
                    suggested["root"].append(file)

                # HTML
                elif ext == ".html":
                    suggested["templates"].append(file)
                    issues.append(f"{file} should be inside templates/")
                    score -= 5

                # CSS
                elif ext == ".css":
                    suggested["static/css"].append(file)
                    issues.append(f"{file} should be inside static/css/")
                    score -= 5

                # JS
                elif ext == ".js":
                    suggested["static/js"].append(file)
                    issues.append(f"{file} should be inside static/js/")
                    score -= 5

                # Images
                elif ext in image_ext:
                    suggested["static/images"].append(file)
                    issues.append(f"{file} should be inside static/images/")
                    score -= 3

                else:
                    suggested["others"].append(file)

    score = max(score, 0)

    status = "Good"

    if issues:
        status = "Needs Improvement"

    return {
    "score": score,
    "status": status,
    "suggestions": issues,
    "suggested_structure": suggested
}