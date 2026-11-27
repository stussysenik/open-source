"""RED/GREEN check for FreeCAD #34572 against the real regex in the checked-out source."""

import ast
import re
import sys

tree = ast.parse(open(sys.argv[1]).read())
patterns = [
    node.args[0].value
    for node in ast.walk(tree)
    if isinstance(node, ast.Call)
    and isinstance(node.func, ast.Attribute)
    and node.func.attr == "findall"
    and node.args
    and isinstance(node.args[0], ast.Constant)
    and isinstance(node.args[0].value, str)
    and "3,5" in node.args[0].value
]
if len(patterns) != 1:
    print(f"FAIL: expected one hyperlink pattern, found {len(patterns)}")
    sys.exit(1)
pattern = patterns[0]

cases = {
    "See /home/roy/Downloads/Unnamed-Circle.pdf": "/home/roy/Downloads/Unnamed-Circle.pdf",
    "See /home/roy/Downloads/test-hyperlinks/UnnamedCircle.pdf": "/home/roy/Downloads/test-hyperlinks/UnnamedCircle.pdf",
}
for text, expected in cases.items():
    found = [match[0] for match in re.findall(pattern, text)]
    if found != [expected]:
        print(f"FAIL: {text!r} -> {found}, expected {[expected]}")
        sys.exit(1)
print("PASS: both dash cases resolve to full absolute paths")
