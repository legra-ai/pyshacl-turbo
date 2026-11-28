"""Run the locally corrected non-JS upstream suite, including parametrized cases."""

import argparse
import ast
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", action="store_true")
    parser.add_argument(
        "--native-graphs",
        action="store_true",
        help="turn every turbo alias on, so the suite's rdflib.Graph() is native",
    )
    parser.add_argument("--output", type=Path)
    args, extra = parser.parse_known_args()
    if args.reference and args.native_graphs:
        parser.error("the reference pySHACL run uses RDFLib graphs")
    source = ROOT / "vendor/pyshacl/test"
    files = []
    for path in sorted(source.rglob("*.py")):
        if "test_js" in path.parts or path.name == "test_108.py":
            continue
        nodes = ast.walk(ast.parse(path.read_text()))
        if any(isinstance(n, ast.FunctionDef) and n.name.startswith("test_") for n in nodes):
            files.append(str(path))
    report = args.output or ROOT / "docs" / (
        "upstream-reference.json" if args.reference else "upstream-coverage.json"
    )
    env = os.environ.copy()
    env["VIRTUAL_ENV"] = sys.prefix
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env.get("PATH", "")
    env["PYTHONPATH"] = os.pathsep.join(
        [str(ROOT / "tests/upstream_support"), str(source.parent), env.get("PYTHONPATH", "")]
    )
    env["PYSHACL_TURBO_UPSTREAM_REPORT"] = str(report.resolve())
    # The suite's own `import pyshacl` selects the engine (ADR 0049): the
    # reference run turns the pyshacl-turbo alias off, the turbo run requires it.
    env.pop("TURBO_ALIAS", None)
    env["PYSHACL_TURBO_ALIAS"] = "0" if args.reference else "1"
    env["PYSHACL_TURBO_UPSTREAM_ENGINE"] = "reference" if args.reference else "turbo"
    # The rdflib-turbo and owlrl-turbo aliases are set explicitly, never inherited.
    graphs = "1" if args.native_graphs else "0"
    env["RDFLIB_TURBO_ALIAS"] = env["OWLRL_TURBO_ALIAS"] = graphs
    env["PYSHACL_TURBO_UPSTREAM_GRAPHS"] = "native" if args.native_graphs else "rdflib"
    result = subprocess.run(
        [
            "uv",
            "run",
            "--no-project",
            "--python",
            sys.executable,
            "python",
            "-m",
            "pytest",
            "-p",
            "upstream_plugin",
            "--continue-on-collection-errors",
            "--tb=short",
            "-q",
            "-o",
            "parametrize_long_str_id_strategy=legacy",
            "-W",
            "ignore::DeprecationWarning:rdflib",
            *files,
            *extra,
        ],
        check=False,
        cwd=source.parent,
        env=env,
    )
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
