def validate(output: str) -> bool:
    lines = output.splitlines()
    return all(line.strip().startswith(("-", "•")) for line in lines)
