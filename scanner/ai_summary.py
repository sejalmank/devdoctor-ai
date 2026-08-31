def generate_summary(stats):

    strengths = []
    weaknesses = []
    recommendations = []

    # Strengths
    if stats["syntax_errors"] == 0:
        strengths.append("No syntax errors detected.")

    if stats["security_issues"] == 0:
        strengths.append("No obvious security issues found.")

    if stats["python_files"] > 0:
        strengths.append("Project structure was successfully analyzed.")

    # Weaknesses
    if stats["todos"] > 0:
        weaknesses.append(f"{stats['todos']} TODO/FIXME comments found.")

    if stats["docstrings"] < stats["functions"]:
        weaknesses.append("Several functions are missing docstrings.")

    if stats["empty_files"] > 0:
        weaknesses.append(f"{stats['empty_files']} empty Python files detected.")

    # Recommendations
    recommendations.append("Add documentation to important functions.")
    recommendations.append("Refactor long functions into smaller reusable methods.")
    recommendations.append("Remove TODO comments before production deployment.")

    return {
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations
    }