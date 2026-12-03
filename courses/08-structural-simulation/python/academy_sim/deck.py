"""Read a CalculiX input deck. This does not solve it."""


def _strip(line):
    if "**" in line:
        line = line[: line.index("**")]
    return line.strip()


def parse_deck(text):
    """Return keyword names, node coordinates, and element records.

    A keyword line starts with one asterisk after the comment strip.
    Data lines keep their order under the keyword that introduced them.
    """
    keywords = []
    nodes = {}
    elements = []
    current = None
    element_type = None
    for raw in text.splitlines():
        line = _strip(raw)
        if not line:
            continue
        if line.startswith("*"):
            name = line.split(",")[0].strip().upper()
            keywords.append(name)
            current = name
            element_type = None
            if name == "*ELEMENT":
                for part in line.split(",")[1:]:
                    if part.strip().upper().startswith("TYPE"):
                        element_type = part.split("=", 1)[1].strip().upper()
            continue
        if current == "*NODE":
            parts = [part.strip() for part in line.split(",") if part.strip()]
            numbers = [float(part) for part in parts]
            nodes[int(numbers[0])] = tuple(numbers[1:])
        elif current == "*ELEMENT":
            parts = [part.strip() for part in line.split(",") if part.strip()]
            elements.append({"type": element_type, "id": int(float(parts[0])), "nodes": [int(float(part)) for part in parts[1:]]})
    return {"keywords": keywords, "nodes": nodes, "elements": elements}
