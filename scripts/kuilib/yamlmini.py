"""Reader for the YAML subset DESIGN.md front matter uses (nested maps of scalars)."""
import re


def _scalar(value):
    value = value.strip()
    if value[:1] in "\"'":
        quote = value[0]
        end = value.find(quote, 1)
        while quote == '"' and end > 0 and value[end - 1] == "\\":
            end = value.find(quote, end + 1)
        return value[1:end] if end > 0 else value[1:]
    return re.sub(r"\s+#.*$", "", value)


def front_matter(text):
    """(tokens dict or None, body text)."""
    text = text.lstrip("\ufeff")
    m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not m:
        return None, text
    root, stack = {}, [(-1, None)]
    stack[0] = (-1, root)
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        pair = re.match(r"""\s*(?:"([^"]+)"|'([^']+)'|([^\s:'"][^:]*?))\s*:(?:\s+(.*))?$""", line)
        if not pair:
            continue
        key = pair.group(1) or pair.group(2) or pair.group(3)
        while stack[-1][0] >= indent:
            stack.pop()
        value = (pair.group(4) or "").strip()
        if value and not value.startswith("#"):
            stack[-1][1][key] = _scalar(value)
        else:
            child = {}
            stack[-1][1][key] = child
            stack.append((indent, child))
    return root, text[m.end():]


def lookup(tokens, path):
    node = tokens
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node
