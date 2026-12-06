import re

def transform(text, step):
    name = step["type"]
    if name == "uppercase": return text.upper()
    if name == "lowercase": return text.lower()
    if name == "strip": return text.strip()
    if name == "replace": return text.replace(step["old"], step["new"])
    if name == "normalize_spaces": return re.sub(r"[ \t]+", " ", text)
    if name == "unique_lines": return "\n".join(dict.fromkeys(text.splitlines()))
    raise ValueError(f"Unknown step: {name}")
