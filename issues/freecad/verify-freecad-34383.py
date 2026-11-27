"""RED/GREEN check for FreeCAD #34383 against the real _equation_creator."""

import ast
import pathlib
import sys
import types

source = pathlib.Path(sys.argv[1]).read_text()
tree = ast.parse(source)
method = next(
    node
    for node in tree.body
    if isinstance(node, ast.FunctionDef) and node.name == "_equation_creator"
)
namespace = {}
exec(compile(ast.Module(body=[method], type_ignores=[]), sys.argv[1], "exec"), namespace)
creator_wrapper = namespace["_equation_creator"]

results = []
for priority in (20, 5, 0):
    equation = types.SimpleNamespace(Priority=priority)
    created = []

    class Creator:
        @staticmethod
        def create(_doc, _name):
            return equation

    solver = types.SimpleNamespace(
        Group=[object()] * 3, addObject=lambda eq: created.append(eq)
    )
    creator_wrapper(Creator, solver, object(), "Equation")
    if not created:
        print("FAIL: equation was not added to the solver")
        sys.exit(1)
    results.append((priority, equation.Priority))
    print(f"creator sets {priority:3d} -> stored {equation.Priority:3d}")

expected = [(20, 20), (5, 5), (0, 252)]
if results != expected:
    print(f"FAIL: {results}, expected {expected}")
    sys.exit(1)
print("PASS: dependency priorities kept, creation order used only as fallback")
