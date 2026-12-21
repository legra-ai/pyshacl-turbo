"""The HTTP service starts and answers like pySHACL 0.40.2's own server."""

import ast
import contextlib
import importlib
import importlib.util
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pyshacl_turbo_ported
import pytest

PORTED = Path(pyshacl_turbo_ported.__file__).parent
ALIASES = ("PYSHACL_TURBO_ALIAS", "RDFLIB_TURBO_ALIAS", "OWLRL_TURBO_ALIAS")
TURBO = "from pyshacl.sh_http import main; main()"
# pySHACL 0.40.2 passes run() an option that Sanic removed after 22.12, the only series
# pySHACL allows. Dropping it lets pySHACL's unchanged handlers run on the locked Sanic.
REFERENCE = """
from sanic import Sanic
run = Sanic.run
Sanic.run = lambda self, *args, legacy=False, **options: run(self, *args, **options)
from pyshacl.sh_http import main
main()
"""
SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix ex: <http://example.org/> .
ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ; sh:minCount 1 ] .
"""
VIOLATION = "@prefix ex: <http://example.org/> . ex:a a ex:C ."
VALID = "@prefix ex: <http://example.org/> . ex:a a ex:C ; ex:p 1 ."


@contextlib.contextmanager
def server(code, alias, log):
    """Run one server process on a free port and yield its base URL."""
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    env = {**os.environ, **dict.fromkeys(ALIASES, alias), "PYSHACL_SERVER_PORT": str(port)}
    with log.open("w") as output:
        process = subprocess.Popen(
            [sys.executable, "-c", code], env=env, stdout=output, stderr=subprocess.STDOUT
        )
        try:
            deadline = time.monotonic() + 60
            while True:
                assert process.poll() is None, log.read_text()
                try:
                    socket.create_connection(("127.0.0.1", port), timeout=1).close()
                    break
                except OSError:
                    assert time.monotonic() < deadline, log.read_text()
                    time.sleep(0.1)
            yield f"http://127.0.0.1:{port}"
        finally:
            process.terminate()
            try:
                process.wait(20)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def post(url, body, accept):
    request = urllib.request.Request(
        url + "/validate",
        json.dumps(body).encode(),
        {"Content-Type": "application/json", "Accept": accept},
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, response.headers["Content-Type"], response.read().decode()
    except urllib.error.HTTPError as error:
        return error.code, error.headers["Content-Type"], error.read().decode()


def test_the_server_answers_validation_requests_like_pyshacl(tmp_path):
    turtle = {"data_graph_format": "turtle", "shapes_graph_format": "turtle"}
    requests = [
        ({"data_graph": data, "shapes_graph": SHAPES, **turtle}, accept)
        for data in (VIOLATION, VALID)
        for accept in ("text/plain", "application/json")
    ]
    requests.append(({"shapes_graph": SHAPES}, "application/json"))
    with (
        server(REFERENCE, "0", tmp_path / "reference.log") as reference,
        server(TURBO, "1", tmp_path / "turbo.log") as turbo,
    ):
        answers = [(post(reference, *row), post(turbo, *row)) for row in requests]
        with urllib.request.urlopen(turbo + "/docs/openapi.json", timeout=60) as response:
            described = json.load(response)["info"]["description"]
    for expected, actual in answers:
        assert actual == expected
    statuses = [actual[0] for _, actual in answers]
    assert statuses == [200, 200, 200, 200, 400]
    assert "MinCountConstraintComponent" in answers[0][1][2]
    assert "PySHACL version: `0.40.2`" in described


def imported_names(path):
    """Yield every module and name a file imports at run time, including inside functions."""
    package = ".".join(("pyshacl_turbo_ported", *path.relative_to(PORTED).parts[:-1]))
    tree = ast.parse(path.read_text(encoding="utf-8"))
    typing_only = {
        child
        for node in ast.walk(tree)
        if isinstance(node, ast.If) and ast.unparse(node.test) == "TYPE_CHECKING"
        for statement in node.body
        for child in ast.walk(statement)
    }
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom) or node in typing_only:
            continue
        module = node.module or ""
        if node.level:
            module = importlib.util.resolve_name("." * node.level + module, package)
        if module.split(".")[0] in {"pyshacl_turbo", "pyshacl_turbo_ported"}:
            yield from ((module, alias.name) for alias in node.names)


@pytest.mark.parametrize(
    "path", sorted(PORTED.rglob("*.py")), ids=lambda path: path.relative_to(PORTED).as_posix()
)
def test_ported_modules_import_only_names_that_exist(path):
    missing = []
    for module, name in imported_names(path):
        try:
            if not hasattr(importlib.import_module(module), name):
                importlib.import_module(f"{module}.{name}")
        except ModuleNotFoundError as error:
            # pyduktape2 publishes no wheels for CPython 3.14 and later.
            if error.name != "pyduktape2" or sys.version_info < (3, 14):
                missing.append(f"{module}.{name}")
    assert not missing
