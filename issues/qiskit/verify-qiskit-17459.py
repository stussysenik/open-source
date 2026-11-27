"""RED/GREEN check for Qiskit #17459 using the real rustworkx and the checked-out coupling.py."""

import importlib.util
import sys
import types

sys.path.insert(0, "pydeps")

qiskit = types.ModuleType("qiskit")
transpiler = types.ModuleType("qiskit.transpiler")
exceptions = types.ModuleType("qiskit.transpiler.exceptions")
exceptions.CouplingError = type("CouplingError", (Exception,), {})
transpiler.exceptions = exceptions
qiskit.transpiler = transpiler
sys.modules["qiskit"] = qiskit
sys.modules["qiskit.transpiler"] = transpiler
sys.modules["qiskit.transpiler.exceptions"] = exceptions

spec = importlib.util.spec_from_file_location("coupling_under_test", sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

expected = [(0, 1), (1, 0), (1, 2), (2, 1)]
for _ in range(50):
    coupling = module.CouplingMap([(0, 1), (1, 2)])
    coupling.make_symmetric()
    if list(coupling.get_edges()) != expected:
        print(f"FAIL: got {list(coupling.get_edges())}, expected {expected}")
        sys.exit(1)
print("PASS: 50/50 runs produced sorted edges")
