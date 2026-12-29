"""Serve what eight upstream tests read from the web, so that CI needs no other server.

The engines still send real HTTP requests; only the address leads to this machine. The
tests and their assertions stay as they are. A test fails when it does not ask for
exactly the files listed here, so a missing redirect cannot go unnoticed.

Six tests read pySHACL's own files: the copies in ``vendor/pyshacl``.

``test_070`` reads the real file, which a CI job downloads once: ``fixture_shapes``.

``test_98`` and ``test_154`` read small files of our own instead of the large real
ones, with what the two pySHACL issues are about:

- Issue 98: a server that sends HTML unless Turtle is asked for, and an imported RDF/XML
  document without a usable content type. pySHACL 0.17.0.post2 fails on them.
- Issue 154: a JSON-LD context for organizations inside organizations, which schema.org
  announces in a ``Link`` header. pySHACL 0.19.1 fails on it, 0.20.0 passes.

No longer covered: reading the real, 1.2 MB http://datashapes.org/schema with its shapes
for all of schema.org, and the real, 210 KB schema.org context; and noticing when these
servers change what they send. The reference pySHACL has a copy of the former built in
and never asks for it.
"""

from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from types import FunctionType
from urllib.parse import urlsplit
from urllib.request import ProxyHandler, build_opener, install_opener

import fixture_shapes

PYSHACL = "https://raw.githubusercontent.com/RDFLib/pySHACL/master/"
VENDORED = Path(__file__).resolve().parents[2] / "vendor/pyshacl"
SHAPES = "/test/resources/cmdline_tests/s1.ttl"
ONTOLOGY = "/test/resources/cmdline_tests/o1.ttl"
DEMETER = "/demeter-shapes.ttl"
SCHEMA = "datashapes.org/schema"
IMPORTED = "topbraid.org/tosh"
SCHEMA_ORG = "schema.org/"
CONTEXT = "schema.org/docs/jsonldcontext.jsonld"

HTML = b"<!DOCTYPE html>\n<html><head><meta charset='utf-8'></head></html>\n"
SCHEMA_TURTLE = b"""\
@prefix owl: <http://www.w3.org/2002/07/owl#> .
<http://datashapes.org/schema> a owl:Ontology ; owl:imports <http://topbraid.org/tosh> .
"""
IMPORTED_XML = b"""\
<?xml version="1.0"?>
<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
    xmlns:owl="http://www.w3.org/2002/07/owl#">
  <owl:Ontology rdf:about="http://topbraid.org/tosh"/>
</rdf:RDF>
"""
CONTEXT_JSON = b"""\
{"@context": {
  "@vocab": "http://schema.org/",
  "name": {"@id": "http://schema.org/name"},
  "subOrganization": {"@id": "http://schema.org/subOrganization"}
}}
"""

PYSHACL_FILES = "pySHACL's files"
OWN_FILES = "files of our own"
DEMETER_FILE = "DEMETER's file"
CASES = {
    "test/test_cmdline.py::test_cmdline_web": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/test_cmdline.py::test_cmdline_jsonld": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/test_extra.py::test_web_retrieve": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/test_extra.py::test_web_retrieve_fail": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/test_extra.py::test_owl_imports": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/test_extra.py::test_owl_imports_fail": (PYSHACL_FILES, {SHAPES, ONTOLOGY}),
    "test/issues/bad_test_070.py::test_070": (DEMETER_FILE, {DEMETER}),
    "test/issues/test_098.py::test_98": (OWN_FILES, {SCHEMA, IMPORTED}),
    "test/issues/test_154.py::test_154": (OWN_FILES, {SCHEMA_ORG, CONTEXT}),
}
BUILT_IN_REFERENCE = "test/issues/test_098.py::test_98"


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # A client that uses this server as its proxy sends the whole address.
        address = urlsplit(self.path)
        name = address.netloc + (address.path or "/")
        content_type, body, headers = self._answer(name)
        if body is None:
            self.send_error(404)
            return
        self.server.requested.add(name)
        self.send_response(200)
        if content_type:
            self.send_header("Content-Type", content_type)
        for header, value in headers.items():
            self.send_header(header, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _answer(self, name):
        if name in (SHAPES, ONTOLOGY):
            return "text/plain; charset=utf-8", (VENDORED / name[1:]).read_bytes(), {}
        if name == DEMETER:
            return "text/plain; charset=utf-8", self.server.demeter, {}
        if name == SCHEMA:
            if "text/turtle" in self.headers.get("Accept", ""):
                return "text/turtle", SCHEMA_TURTLE, {}
            return "text/html", HTML, {}
        if name == IMPORTED:
            return None, IMPORTED_XML, {}
        if name == SCHEMA_ORG:
            link = '</docs/jsonldcontext.jsonld>; rel="alternate"; type="application/ld+json"'
            return "text/html", HTML, {"Link": link}
        if name == CONTEXT:
            return "application/ld+json", CONTEXT_JSON, {}
        return None, None, {}

    def log_message(self, *args):
        pass


class LocalWeb:
    """The server, and the redirect to it for one test at a time."""

    def __init__(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.server.requested = set()
        self.address = f"http://127.0.0.1:{self.server.server_port}/"
        Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def run(self, case, module, *, reference):
        """Around one test: redirect it, and check afterwards what it asked for."""
        files, expected = CASES[case]
        if reference and case == BUILT_IN_REFERENCE:
            expected = set()
        self.server.requested.clear()
        if files == DEMETER_FILE:
            # Before the test, so that a failed download is the error that shows.
            self.server.demeter = fixture_shapes.load()
        if files == OWN_FILES:
            with _http_proxy(self.address):
                yield
        else:
            self._replace_address(module)
            yield
        requested = set(self.server.requested)
        if requested != expected:
            raise AssertionError(
                f"{case} asked the local web server for {sorted(requested)}, "
                f"not for {sorted(expected)}"
            )

    def _replace_address(self, module):
        """Replace the address in the texts of a test module; an HTTPS proxy could not
        answer without a certificate."""

        def local(value):
            if not isinstance(value, str):
                return value
            value = value.replace(fixture_shapes.SHAPES, self.address + DEMETER[1:])
            return value.replace(PYSHACL, self.address)

        for name, value in list(vars(module).items()):
            if isinstance(value, FunctionType) and value.__module__ == module.__name__:
                code = value.__code__
                value.__code__ = code.replace(co_consts=tuple(map(local, code.co_consts)))
            elif isinstance(value, str):
                setattr(module, name, local(value))


@contextmanager
def _http_proxy(address):
    """Send plain HTTP requests to `address`, whatever server they name."""
    install_opener(build_opener(ProxyHandler({"http": address})))
    try:
        yield
    finally:
        install_opener(build_opener())
