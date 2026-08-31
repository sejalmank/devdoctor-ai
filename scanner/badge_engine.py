def generate_badges(stats):

    badges = []

    if stats["health_score"] >= 100:
        badges.append({
            "icon": "⭐",
            "title": "Perfect Score",
            "description": "Your project achieved 100/100 health."
        })

    if stats["syntax_errors"] == 0:
        badges.append({
            "icon": "✨",
            "title": "Syntax Master",
            "description": "No syntax errors detected."
        })

    if stats["security_issues"] == 0:
        badges.append({
            "icon": "🛡️",
            "title": "Secure Coder",
            "description": "No security issues detected."
        })

    if stats["python_files"] >= 10:
        badges.append({
            "icon": "📂",
            "title": "Project Builder",
            "description": "Well organized Python project."
        })

    if stats["todos"] == 0:
        badges.append({
            "icon": "🧹",
            "title": "Clean Project",
            "description": "No TODO comments found."
        })

    if stats["docstrings"] >= stats["functions"] and stats["functions"] > 0:
        badges.append({
            "icon": "📖",
            "title": "Documentation Hero",
            "description": "Every function has documentation."
        })

    return badges