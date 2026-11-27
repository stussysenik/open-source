"""RED/GREEN check for FreeCAD #33978.

Extracts the exact step_time block from importFrd() in the checked-out
importCcxFrdResults.py, so the test runs the real source lines.
"""

import ast
import math
import pathlib
import sys

source = pathlib.Path(sys.argv[1]).read_text()
tree = ast.parse(source)
func = next(
    node
    for node in tree.body
    if isinstance(node, ast.FunctionDef) and node.name == "importFrd"
)
loop = next(
    node
    for node in ast.walk(func)
    if isinstance(node, ast.For)
    and isinstance(node.target, ast.Name)
    and node.target.id == "result_set"
)
block = []
for node in loop.body:
    if isinstance(node, ast.Assign) and any(
        isinstance(t, ast.Name) and t.id == "step_time" for t in node.targets
    ):
        block.append(node)
    elif isinstance(node, ast.If) and any(
        isinstance(child, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "step_time" for t in child.targets)
        for child in ast.walk(node)
    ):
        block.append(node)
if len(block) != 3:
    print(f"FAIL: found {len(block)} step_time statements, expected 3")
    sys.exit(1)

body = block + [ast.Return(value=ast.Name(id="step_time", ctx=ast.Load()))]
wrapper = ast.Module(
    body=[
        ast.FunctionDef(
            name="compute_step_time",
            args=ast.arguments(
                posonlyargs=[],
                args=[ast.arg(arg="result_set"), ast.arg(arg="result_analysis_type")],
                kwonlyargs=[],
                kw_defaults=[],
                defaults=[],
            ),
            body=body,
            decorator_list=[],
        )
    ],
    type_ignores=[],
)
namespace = {"math": math}
exec(compile(ast.fix_missing_locations(wrapper), sys.argv[1], "exec"), namespace)
compute = namespace["compute_step_time"]

cases = [
    ("frequency", 0.001, 0.001),
    ("frequency", 12.3456, 12.3456),
    ("static", 0.001, 0.0),
    ("frequency", float("inf"), 0),
]
failed = False
for analysis, time, expected in cases:
    got = compute({"time": time}, analysis)
    status = "PASS" if got == expected else "FAIL"
    if got != expected:
        failed = True
    print(f"{status} {analysis} {time} -> {got}, expected {expected}")
sys.exit(1 if failed else 0)
