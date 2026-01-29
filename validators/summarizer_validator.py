def validate(output: str, research_output: str) -> bool:
    return "summary" in output.lower() and len(output.split()) < 250
