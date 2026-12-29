"""Shapes and data in one input: every kind of input and every function gives pySHACL's answer."""

import io
import os
import subprocess
import sys
import threading
from functools import partial
from http.server import BaseHTTPRequestHandler, HTTPServer

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import RDF, SH, Graph, URIRef

TEXT = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ; sh:minCount 1 ] ;
  sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:x ] .
ex:a a ex:C .
"""
FORMATS = {"ttl": "turtle", "nt": "nt", "jsonld": "json-ld", "rdf": "xml"}
MADE = URIRef("http://e/made")


class Counted(io.BytesIO):
    """Counts how often it is read."""

    def __init__(self):
        super().__init__(TEXT.encode())
        self.reads = 0

    def read(self, *size):
        self.reads += 1
        return super().read(*size)


class Pipe(io.RawIOBase):
    """Something that can't go back to its start."""

    def __init__(self):
        self._content = io.BytesIO(TEXT.encode())

    def readable(self):
        return True

    def readinto(self, buffer):
        return self._content.readinto(buffer)


def _opened(path, mode="rb", position=0):
    stream = path.open(mode)
    if position is None:
        stream.read()
    else:
        stream.seek(position)
    return stream


STREAMS = {
    "binary file": _opened,
    "text file": partial(_opened, mode="r"),
    "file at another place": partial(_opened, position=9),
    "file at its end": partial(_opened, position=None),
    "BytesIO": lambda path: io.BytesIO(path.read_bytes()),
    "StringIO": lambda path: io.StringIO(path.read_text()),
    "pipe": lambda path: io.BufferedReader(Pipe()),
}
INPUTS = {
    "text": lambda path: path.read_text(),
    "bytes": lambda path: path.read_bytes(),
    "name": str,
    "path": lambda path: path,
    "file address": lambda path: path.as_uri(),
    "graph": lambda path: Graph().parse(path),
    **STREAMS,
}
# pySHACL doesn't take the first two. It reads a pipe twice, and never stops the second time.
OURS_ONLY = {"path": str, "StringIO": STREAMS["BytesIO"], "pipe": STREAMS["BytesIO"]}
CALLS = {
    "validate": lambda engine, data: engine.validate(data),
    "rdfs": lambda engine, data: engine.validate(data, inference="rdfs"),
    "owlrl": lambda engine, data: engine.validate(data, inference="owlrl"),
    "both": lambda engine, data: engine.validate(data, inference="both"),
    "advanced": lambda engine, data: engine.validate(data, advanced=True),
    "meta": lambda engine, data: engine.validate(data, meta_shacl=True),
    "meta and rdfs": lambda engine, data: engine.validate(data, meta_shacl=True, inference="rdfs"),
    "as shapes too": lambda engine, data: engine.validate(data, shacl_graph=data),
    "as shapes too, meta": lambda engine, data: engine.validate(
        data, shacl_graph=data, meta_shacl=True
    ),
    "as ontology too": lambda engine, data: engine.validate(data, ont_graph=data),
    "as everything": lambda engine, data: engine.validate(
        data, shacl_graph=data, ont_graph=data, inference="rdfs"
    ),
    "only shapes": lambda engine, data: engine.validate(TEXT, shacl_graph=data, meta_shacl=True),
    "only data": lambda engine, data: engine.validate(data, shacl_graph=TEXT),
}


@pytest.fixture
def path(tmp_path):
    path = tmp_path / "both.ttl"
    path.write_text(TEXT)
    return path


def _results(report):
    return len(list(report.subjects(RDF.type, SH.ValidationResult)))


@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize("kind", INPUTS)
def test_validation(kind, call, path):
    expected = CALLS[call](pyshacl, OURS_ONLY.get(kind, INPUTS[kind])(path))
    outcome = CALLS[call](turbo, INPUTS[kind](path))
    assert outcome[0] is expected[0] is False
    assert _results(outcome[1]) == _results(expected[1]) == 1


@pytest.mark.parametrize("inference", [None, "rdfs"])
@pytest.mark.parametrize("kind", INPUTS)
def test_rules(kind, inference, path):
    result = turbo.shacl_rules(INPUTS[kind](path), inference=inference)
    graph = result.impl
    assert MADE in {row[1] for row in (graph.quads() if graph.context_aware else graph)}


@pytest.mark.parametrize("kind", STREAMS)
def test_each_of_several_inputs_gets_the_shapes(kind, path):
    streams = [STREAMS[kind](path), STREAMS[kind](path)]
    results = turbo.validate_each(streams, shacl_graph=STREAMS[kind](path))
    assert [results[index][0] for index in results] == [False, False]
    assert turbo.validate([STREAMS[kind](path), "@prefix ex: <http://e/> . ex:b a ex:C ."])[0] is (
        False
    )


@pytest.mark.parametrize("kind", STREAMS)
def test_compiled_shapes(kind, path):
    compiled = turbo.compile_shapes(STREAMS[kind](path))
    assert compiled.validate(STREAMS[kind](path))[0] is False
    assert turbo.meta_validate(STREAMS[kind](path))[0] is True


@pytest.mark.parametrize("call", CALLS)
def test_an_input_is_read_exactly_once(call):
    stream = Counted()
    assert CALLS[call](turbo, stream)[0] is False
    assert stream.reads == 1
    stream = Counted()
    turbo.shacl_rules(stream, shacl_graph=stream, ont_graph=stream)
    assert stream.reads == 1


# Each option once. An empty list is the plain call.
OPTIONS = [
    [],
    ["-i", "rdfs"],
    ["-i", "owlrl"],
    ["-i", "both"],
    ["-m"],
    ["-a"],
    ["-j"],
    ["-im"],
    ["-d"],
    ["-w"],
    ["--allow-info"],
    ["--abort"],
    ["-it"],
    ["-s", "FILE"],
    ["-e", "FILE"],
    ["-s", "FILE", "-e", "FILE", "-m", "-i", "rdfs"],
    ["-df", "turtle"],
    ["--focus", "http://e/a"],
    ["--shape", "http://e/S"],
    ["--max-depth", "9"],
    ["-f", "turtle"],
    ["-f", "json-ld"],
    ["-f", "nt"],
    ["-f", "xml"],
    ["-f", "table"],
]


def _command(package, arguments, **options):
    run = subprocess.run(
        [sys.executable, "-m", package, *arguments], capture_output=True, check=False, **options
    )
    return run.returncode, run.stdout.decode(), run.stderr.decode()


@pytest.mark.parametrize("options", OPTIONS, ids=" ".join)
def test_the_command_line(options, path):
    arguments = [str(path) if option == "FILE" else option for option in options]
    expected = _command("pyshacl", [*arguments, str(path)])
    outcome = _command("pyshacl_turbo", [*arguments, str(path)])
    assert outcome[0] == expected[0] == 1, outcome[2]
    assert "MinCount" in outcome[1]


@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("suffix", FORMATS)
def test_the_command_line_with_other_formats(suffix, inference, tmp_path):
    path = tmp_path / f"both.{suffix}"
    Graph().parse(data=TEXT, format="turtle").serialize(path, format=FORMATS[suffix])
    for package in ("pyshacl", "pyshacl_turbo"):
        assert _command(package, ["-i", inference, str(path)])[0] == 1
    assert turbo.validate(path.open("rb"), data_graph_format=FORMATS[suffix])[0] is False


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_the_command_line_with_standard_input(inference):
    for package in ("pyshacl", "pyshacl_turbo"):
        assert _command(package, ["-i", inference, "-"], input=TEXT.encode())[0] == 1


def test_a_pipe_without_a_name():
    out, into = os.pipe()
    os.write(into, TEXT.encode())
    os.close(into)
    with os.fdopen(out, "rb") as stream:
        assert turbo.validate(stream)[0] is False


def test_an_address_on_the_web():
    class Handler(BaseHTTPRequestHandler):
        requests = 0

        def do_GET(self):
            type(self).requests += 1
            self.send_response(200)
            self.send_header("Content-Type", "text/turtle")
            self.end_headers()
            self.wfile.write(TEXT.encode())

        def log_message(self, *_):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        address = f"http://127.0.0.1:{server.server_port}/both.ttl"
        assert turbo.validate(address)[0] is False
        assert turbo.validate(address, inference="rdfs")[0] is False
    finally:
        server.shutdown()
        server.server_close()


def test_names_in_a_stream_are_relative_to_its_file(tmp_path):
    path = tmp_path / "relative.ttl"
    path.write_text(TEXT + "<#b> a ex:C .\n")
    with path.open("rb") as stream:
        report = turbo.validate(stream)[1]
    assert URIRef(path.resolve().as_uri() + "#b") in set(report.objects(None, SH.focusNode))
