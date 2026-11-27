"""RED/GREEN check for FreeCAD #34416 against the real heat_writer.py method."""

import ast
import itertools
import sys
import types


class Quantity:
    def __init__(self, value, _unit=None):
        self.value = value

    def __mul__(self, other):
        return Quantity(self.value * other.value)

    def __truediv__(self, other):
        return Quantity(self.value / other.value if other.value else float("inf"))

    def getValueAs(self, _unit):
        return self

    @property
    def Value(self):
        return self.value


free_cad = types.ModuleType("FreeCAD")
free_cad.Units = types.SimpleNamespace(Quantity=Quantity)


class WriteError(Exception):
    pass


general_writer = types.SimpleNamespace(WriteError=WriteError)

source = open(sys.argv[1]).read()
tree = ast.parse(source)
method = next(
    node
    for node in ast.walk(tree)
    if isinstance(node, ast.ClassDef)
    and node.name == "Heatwriter"
    for node in node.body
    if isinstance(node, ast.FunctionDef) and node.name == "_outputHeatBodyForce"
)
namespace = {"FreeCAD": free_cad, "itertools": itertools, "general_writer": general_writer}
exec(compile(ast.Module(body=[method], type_ignores=[]), sys.argv[1], "exec"), namespace)
heat_writer = namespace["_outputHeatBodyForce"]

face = types.SimpleNamespace(Volume=0.0)
body = types.SimpleNamespace(getSubObject=lambda _sub: face)
material = types.SimpleNamespace(
    References=[(body, ["Face1"])], Material={"Density": 8960.0}
)
obj = types.SimpleNamespace(
    Mode="Total Power",
    References=[(body, ["Face1"])],
    TotalPower=Quantity(10.0),
)
writer = types.SimpleNamespace(
    getMember=lambda _type: [material],
    bodyForce=lambda *_args: None,
)
instance = types.SimpleNamespace(write=writer)

try:
    heat_writer(instance, obj, "Body001")
except WriteError as error:
    message = str(error)
    if "volume" in message.lower() and "Dissipation Rate" in message:
        print("PASS: 2D body raises a clear WriteError")
        sys.exit(0)
    print(f"FAIL: wrong message: {message!r}")
    sys.exit(1)
except Exception as error:
    print(f"FAIL: wrong exception {type(error).__name__}: {error}")
    sys.exit(1)

print("FAIL: no error raised for a 2D body")
sys.exit(1)
