def generate_structure_explanation(framework, missing_structure):

    explanations = []


    for item in missing_structure:


        if item == "templates":

            explanations.append({

                "item": "templates",

                "title": "Missing templates folder",

                "why": 
                "Flask uses the templates folder to store HTML pages rendered by the application.",

                "fix":
                "Create templates folder and add HTML files like index.html."

            })


        elif item == "static":

            explanations.append({

                "item": "static",

                "title": "Missing static folder",

                "why":
                "Static files like CSS, JavaScript, and images are stored here.",

                "fix":
                "Create static folder with css, js and images directories."

            })


        elif item == "requirements.txt":

            explanations.append({

                "item": "requirements.txt",

                "title": "Missing dependency file",

                "why":
                "requirements.txt allows other developers to install project libraries.",

                "fix":
                "Generate requirements.txt using installed packages."

            })


        elif item == "README.md":

            explanations.append({

                "item": "README.md",

                "title": "Missing documentation",

                "why":
                "README helps developers understand and use the project.",

                "fix":
                "Create README.md with project instructions."

            })


    return explanations