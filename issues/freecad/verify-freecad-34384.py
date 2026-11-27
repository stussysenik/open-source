"""RED/GREEN check for FreeCAD #34384 across the three Elmer material writers."""

import ast
import sys
import types


class WriteError(Exception):
    pass


class Quantity:
    def __init__(self, value):
        self.value = value

    def getValueAs(self, _unit):
        return self

    @property
    def Value(self):
        return self.value


namespace = {
    "general_writer": types.SimpleNamespace(WriteError=WriteError),
    "Units": types.SimpleNamespace(Quantity=Quantity),
}


def extract(path, class_name, method_name):
    tree = ast.parse(open(path).read())
    cls = next(
        node
        for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == class_name
    )
    return next(
        node
        for node in cls.body
        if isinstance(node, ast.FunctionDef) and node.name == method_name
    )


materials = [
    types.SimpleNamespace(
        Material={"Name": "Copper", "Density": 8960, "ThermalConductivity": 398, "SpecificHeat": 385, "ElectricalConductivity": 1},
        References=[("Body", ["Body1"])],
    ),
    types.SimpleNamespace(
        Material={"Name": "Invar", "Density": 8050, "ThermalConductivity": 13.5, "SpecificHeat": 500, "ElectricalConductivity": 2},
        References=[("Body", ["Body2"])],
    ),
    types.SimpleNamespace(
        Material={"Name": "Default", "Density": 50, "ThermalConductivity": 50, "SpecificHeat": 50, "ElectricalConductivity": 3},
        References=[],
    ),
]

failures = 0
for path, class_name, method_name in [
    (sys.argv[1], "Heatwriter", "handleHeatMaterial"),
    (sys.argv[2], "Flowwriter", "handleFlowMaterial"),
    (sys.argv[3], "SCwriter", "handleStaticCurrentMaterial"),
]:
    method = extract(path, class_name, method_name)
    exec(
        compile(ast.Module(body=[method], type_ignores=[]), path, "exec"),
        namespace,
    )
    function = namespace[method_name]

    assigned = {}
    writer = types.SimpleNamespace(
        getMember=lambda _type: materials,
        getAllBodies=lambda: ["Body1", "Body2"],
        getSingleMember=lambda _type: None,
        getDensity=lambda mat: mat["Density"],
        convert=lambda value, _unit: value,
        material=lambda name, key, value: assigned.__setitem__((name, key), value),
    )
    function(types.SimpleNamespace(write=writer), ["Body1", "Body2"])

    expected = {("Body1", "Name"): "Copper", ("Body2", "Name"): "Invar"}
    actual = {key: assigned.get(key) for key in expected}
    if actual != expected:
        print(f"FAIL {method_name}: {actual}, expected {expected}")
        failures += 1
    else:
        print(f"PASS {method_name}")

sys.exit(1 if failures else 0)
