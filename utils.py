def format_output(data):
    if "error" in data:
        return f"Error: {data['error']}"

    formatted = ""
    for idx, idea in enumerate(data["ranked_ideas"], 1):
        formatted += f"## {idx}. {idea['name']}\n"
        formatted += f"Description: {idea['description']}\n"
        formatted += f"Nemotron Advantage: {idea['nemotron_advantage']}\n"
        formatted += f"Tech Stack: {idea['tech_stack']}\n"
        formatted += f"Difficulty: {idea['difficulty']}\n"
        formatted += f"Impact: {idea['impact']}\n\n"

    formatted += "\n---\n\n"
    formatted += "## README Template\n"
    formatted += data["readme_template"]
    formatted += "\n\n---\n\n"
    formatted += "## Code Skeleton\n"
    formatted += data["code_skeleton"]
    formatted += "\n\n---\n\n"
    formatted += "## Launch Post\n"
    formatted += data["launch_post"]

    return formatted
