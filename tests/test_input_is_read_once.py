"""Shapes and data in one input: every kind of input and every function gives pySHACL's answer."""

import gzip
import io
import os
import subprocess
import sys
import tempfile
import threading
from functools import partial
from http.server import BaseHTTPRequestHandler, HTTPServer

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo._sources import reads_once
from pyshacl_turbo.rdf import load_from_source
from rdflib import RDF, SH, Dataset, Graph, URIRef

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

    def __init__(self, content):
        self._content = io.BytesIO(content)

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


ON_WINDOWS = sys.platform == "win32"


def _spooled(path):
    stream = tempfile.SpooledTemporaryFile()  # noqa: SIM115 - the test uses it open
    stream.write(path.read_bytes())
    return stream


def _compressed(path):
    packed = path.with_suffix(".ttl.gz")
    packed.write_bytes(gzip.compress(path.read_bytes()))
    return gzip.open(packed)


STREAMS = {
    "binary file": _opened,
    "text file": partial(_opened, mode="r"),
    "file at another place": partial(_opened, position=9),
    "file at its end": partial(_opened, position=None),
    "BytesIO": lambda path: io.BytesIO(path.read_bytes()),
    "StringIO": lambda path: io.StringIO(path.read_text()),
    "text wrapper": lambda path: io.TextIOWrapper(io.BytesIO(path.read_bytes())),
    "buffered reader": lambda path: io.BufferedReader(io.BytesIO(path.read_bytes())),
    "compressed file": _compressed,
    "unbuffered file": lambda path: path.open("rb", buffering=0),
    "temporary file": _spooled,
    "pipe": lambda path: io.BufferedReader(Pipe(path.read_bytes())),
}


def _named_pipe(path):
    """A pipe with a name, as the shell makes one for <(...). It can be read only once."""
    pipe = path.with_name(f"pipe-{len(list(path.parent.iterdir()))}.ttl")
    os.mkfifo(pipe)
    threading.Thread(target=pipe.write_bytes, args=(path.read_bytes(),), daemon=True).start()
    return str(pipe)


INPUTS = {
    "text": lambda path: path.read_text(),
    "bytes": lambda path: path.read_bytes(),
    "name": str,
    "path": lambda path: path,
    "file address": lambda path: path.as_uri(),
    "graph": lambda path: Graph().parse(path),
    "name of a pipe": _named_pipe,
    **STREAMS,
}
KINDS = [
    pytest.param(kind, marks=pytest.mark.skipif(ON_WINDOWS, reason="Windows has no named pipes"))
    if kind == "name of a pipe"
    else kind
    for kind in INPUTS
]
# pySHACL doesn't take these, so it gets the same content in another way. It does take a pipe,
# but never stops when it has to read it twice.
OURS_ONLY = {
    "path": str,
    "name of a pipe": STREAMS["BytesIO"],
    **dict.fromkeys(["StringIO", "unbuffered file", "temporary file", "pipe"], STREAMS["BytesIO"]),
}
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
@pytest.mark.parametrize("kind", KINDS)
def test_validation(kind, call, path):
    expected = CALLS[call](pyshacl, OURS_ONLY.get(kind, INPUTS[kind])(path))
    outcome = CALLS[call](turbo, INPUTS[kind](path))
    assert outcome[0] is expected[0] is False
    assert _results(outcome[1]) == _results(expected[1]) == 1


@pytest.mark.parametrize("inference", [None, "rdfs"])
@pytest.mark.parametrize("kind", KINDS)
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


@pytest.mark.parametrize("meta", [False, True])
@pytest.mark.parametrize("kind", STREAMS)
def test_each_mode_gives_the_answers_of_pyshacl(kind, meta, path):
    """The shapes and the ontology are streams, and there are three data graphs."""
    data = [TEXT, "@prefix ex: <http://e/> .\nex:b a ex:Low .", TEXT]
    ontology = path.with_name("ontology.ttl")
    ontology.write_text(
        "@prefix ex: <http://e/> .\n"
        "ex:Low <http://www.w3.org/2000/01/rdf-schema#subClassOf> ex:C .\n"
    )
    outcomes = []
    for engine, stream in (
        (pyshacl, OURS_ONLY.get(kind, STREAMS[kind])),
        (turbo, STREAMS[kind]),
    ):
        results = engine.validate(
            data,
            shacl_graph=stream(path),
            ont_graph=stream(ontology),
            meta_shacl=meta,
            multi_data_graphs_mode="validate_each",
        )
        outcomes.append({str(index): results[index][0] for index in results})
    assert list(outcomes[1].values()) == [False, False, False]
    assert list(outcomes[0].values()) == [False, False, False]


@pytest.mark.parametrize("kind", STREAMS)
def test_shapes_and_ontology_in_one_stream(kind, path):
    """Only the ontology says that ex:b is an ex:C."""
    path.write_text(TEXT + "ex:Low <http://www.w3.org/2000/01/rdf-schema#subClassOf> ex:C .\n")
    data = "@prefix ex: <http://e/> .\nex:b a ex:Low ."
    for engine, make in ((pyshacl, OURS_ONLY.get(kind, STREAMS[kind])), (turbo, STREAMS[kind])):
        stream = make(path)
        assert engine.validate(data, shacl_graph=stream, ont_graph=stream)[0] is False


@pytest.mark.parametrize("kind", STREAMS)
def test_a_stream_can_be_loaded_and_used_again(kind, path):
    stream = STREAMS[kind](path)
    size = len(load_from_source(stream))
    assert size == len(Graph().parse(path))
    if kind != "pipe":
        assert stream.tell() == 0
        assert len(load_from_source(stream)) == size
        assert [turbo.validate(stream)[0] for _ in range(2)] == [False, False]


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


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_the_reference_is_pyshacl_itself():
    code = "import pyshacl.validator; print(pyshacl.validator.__file__)"
    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert "turbo" not in run.stdout.rpartition("site-packages")[2]
    assert "turbo" not in pyshacl.validate.__module__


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


@pytest.mark.skipif(ON_WINDOWS, reason="Windows has no /dev/stdin")
@pytest.mark.parametrize("piped", [False, True])
@pytest.mark.parametrize(
    "arguments",
    [
        ["-df", "turtle", "/dev/stdin"],
        ["-m", "-df", "turtle", "/dev/stdin"],
        ["-m", "-s", "/dev/stdin", "-sf", "turtle", "FILE"],
        ["-s", "/dev/stdin", "-sf", "turtle", "-e", "/dev/stdin", "-ef", "turtle", "FILE"],
        ["-s", "/dev/stdin", "-sf", "turtle", "-m", "FILE", "FILE", "--validate-each"],
    ],
    ids=" ".join,
)
def test_the_name_of_standard_input(arguments, piped, path):
    arguments = [str(path) if argument == "FILE" else argument for argument in arguments]
    with path.open("rb") as stream:
        given = {"input": TEXT.encode()} if piped else {"stdin": stream}
        code, text, error = _command("pyshacl_turbo", arguments, **given)
    assert (code, "Conforms: False" in text) == (1, True), error
    assert "Conforms: True" not in text


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_the_command_for_rules(inference, path):
    """The shapes and their rules are in the data file."""
    found = []
    for package, arguments in (("pyshacl.cli_rules", []), ("pyshacl_turbo", ["--rules"])):
        code, text, error = _command(package, [*arguments, "-i", inference, str(path)])
        assert code == 0, error
        graph = Dataset(default_union=True).parse(data=text, format="trig")
        found.append(set(graph.subject_objects(MADE)))
    assert found[0] == found[1]
    assert len(found[1]) == 1


def test_an_ordinary_file_is_not_kept(path):
    given = []
    reads_once(lambda *args, **options: given.extend([*args, *options.values()]))(
        str(path), str(path), [str(path)], shacl_graph=path, ont_graph="no such file", other=1
    )
    assert given == [str(path), str(path), [str(path)], path, "no such file", 1]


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


@pytest.mark.parametrize("role", ["data_graph", "shacl_graph", "ont_graph"])
def test_a_closed_file_is_the_error_of_pyshacl(role, path):
    for engine in (pyshacl, turbo):
        with path.open("rb") as stream:
            pass
        given = {"data_graph": TEXT, "shacl_graph": TEXT, role: stream}
        with pytest.raises(RuntimeError, match="Error opening graph from source"):
            engine.validate(given.pop("data_graph"), **given)
