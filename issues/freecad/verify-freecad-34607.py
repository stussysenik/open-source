"""RED/GREEN check for FreeCAD #34607.

Compiles the *exact* setFromGCode body (and the new helper, when present)
extracted from the checked-out Command.cpp, with minimal stubs for Boost and
Base. No FreeCAD build needed.
"""

import pathlib
import subprocess
import sys
import tempfile


def extract(source, signature):
    start = source.index(signature)
    brace = source.index("{", start)
    depth = 0
    for i in range(brace, len(source)):
        if source[i] == "{":
            depth += 1
        elif source[i] == "}":
            depth -= 1
            if depth == 0:
                return source[start : i + 1]
    raise ValueError(f"unbalanced braces for {signature}")


source = pathlib.Path(sys.argv[1]).read_text()
method = extract(source, "void Command::setFromGCode").replace(
    "void Command::setFromGCode", "void setFromGCode", 1
)

helper = ""
if "findAnnotationSeparator" in source:
    helper = extract(source, "std::size_t findAnnotationSeparator")

harness = f"""
#include <cctype>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <variant>

namespace boost {{
inline void to_upper(std::string& s) {{
    for (char& c : s) c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
}}
}}
namespace Base {{
struct BadFormatError : std::runtime_error {{
    explicit BadFormatError(const char* m) : std::runtime_error(m) {{}}
}};
}}
using namespace Base;

{helper}

class Command {{
public:
    std::string Name;
    std::map<std::string, double> Parameters;
    std::map<std::string, std::variant<std::string, double>> Annotations;
    void setAnnotations(const std::string&) {{ Annotations["note"] = "seen"; }}
    {method}
}};

struct Case {{ const char* input; const char* name; bool annotation; }};

int main() {{
    Case cases[] = {{
        {{"(a comment; with a semicolon)", "(a comment; with a semicolon)", false}},
        {{"(Tool: 6mm; 2 flute)", "(Tool: 6mm; 2 flute)", false}},
        {{"(a;b)", "(a;b)", false}},
        {{"G0 X1 Y2 ; note", "G0", true}},
        {{"G1 F100 X5 ; note; more", "G1", true}},
    }};
    for (const auto& test : cases) {{
        Command c;
        c.setFromGCode(test.input);
        bool has_annotation = c.Annotations.count("note") != 0;
        if (c.Name != test.name || has_annotation != test.annotation) {{
            std::cout << "FAIL " << test.input << " -> " << c.Name
                      << " annotation=" << has_annotation << "\\n";
            return 1;
        }}
    }}
    std::cout << "PASS: 5 cases\\n";
    return 0;
}}
"""

with tempfile.TemporaryDirectory() as tmp:
    cpp = pathlib.Path(tmp) / "harness.cpp"
    binary = pathlib.Path(tmp) / "harness"
    cpp.write_text(harness)
    compile_result = subprocess.run(
        ["clang++", "-std=c++17", "-w", str(cpp), "-o", str(binary)],
        capture_output=True,
        text=True,
    )
    if compile_result.returncode:
        print("FAIL compile:", compile_result.stderr[:800])
        sys.exit(1)
    run_result = subprocess.run([str(binary)], capture_output=True, text=True)
    output = run_result.stdout.strip()
    if run_result.returncode == 0:
        print(f"PASS: {output}")
        sys.exit(0)
    print(f"FAIL: {output}")
    sys.exit(1)
