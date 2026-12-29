"""The local web server of the upstream suite answers as the real servers do."""

import hashlib
import importlib.util
import sys
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import pytest

sys.path.insert(0, str(Path(__file__).parent / "upstream_support"))
import fixture_shapes
import local_web

WEB_TEST = "test/test_extra.py::test_web_retrieve"
SCHEMA_TEST = "test/issues/test_098.py::test_98"


@pytest.fixture
def web():
    server = local_web.LocalWeb()
    yield server
    server.close()


def run(web, case, module, *, reference=False):
    for _ in web.run(case, module, reference=reference):
        module.test()


@pytest.fixture
def module_with(tmp_path):
    def load(source):
        path = tmp_path / "upstream_module.py"
        path.write_text(f"from urllib.request import Request, urlopen\n{source}")
        spec = importlib.util.spec_from_file_location("upstream_module", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    return load


READS = f"""
ONTOLOGY = "read <{local_web.PYSHACL}{local_web.ONTOLOGY[1:]}>"
def test():
    urlopen("{local_web.PYSHACL}{local_web.SHAPES[1:]}")
    urlopen(ONTOLOGY[6:-1])
"""


def test_addresses_in_functions_and_texts_of_a_module_are_redirected(web, module_with):
    module = module_with(READS)
    run(web, WEB_TEST, module)
    assert module.ONTOLOGY.startswith(f"read <{web.address}")


def test_a_test_that_does_not_ask_for_its_files_fails(web, module_with):
    with pytest.raises(AssertionError, match="asked the local web server for"):
        run(web, WEB_TEST, module_with("def test(): pass"))


@pytest.mark.parametrize("accept", ["text/turtle", "text/html"])
def test_the_schema_is_turtle_only_when_asked_for(web, module_with, accept):
    module = module_with(f"""
def test():
    global media
    request = Request("http://datashapes.org/schema", headers={{"Accept": "{accept}"}})
    media = urlopen(request).headers["Content-Type"]
    urlopen("http://topbraid.org/tosh")
""")
    run(web, SCHEMA_TEST, module)
    assert module.media == accept


def test_the_reference_has_the_schema_built_in(web, module_with):
    run(web, SCHEMA_TEST, module_with("def test(): pass"), reference=True)


def test_other_files_do_not_exist(web):
    with pytest.raises(HTTPError, match="404"):
        urlopen(web.address + "test/resources/cmdline_tests/d1.ttl")


@pytest.fixture
def server(monkeypatch):
    """The answers of the shapes' server, one for each request, and the pauses."""
    answers, pauses = [], []

    def answer(url, timeout):
        assert url == fixture_shapes.SHAPES
        result = answers.pop(0)
        if isinstance(result, bytes):
            return BytesIO(result)
        raise result if isinstance(result, OSError) else HTTPError(url, result, "no", {}, None)

    monkeypatch.setattr(fixture_shapes, "urlopen", answer)
    monkeypatch.setattr(fixture_shapes.time, "sleep", pauses.append)
    monkeypatch.setattr(fixture_shapes, "SHAPES_SHA256", hashlib.sha256(b"shapes").hexdigest())
    monkeypatch.delenv(fixture_shapes.FILE_VARIABLE, raising=False)
    return answers, pauses


@pytest.mark.parametrize("failure", [503, 429, URLError("no route"), ConnectionResetError()])
def test_the_shapes_are_downloaded_again_after_an_outage(server, failure):
    answers, pauses = server
    answers += [failure, failure, b"shapes"]
    assert fixture_shapes.load() == b"shapes"
    assert pauses == [2, 5]


def test_other_shapes_fail_at_once(server):
    answers, pauses = server
    answers += [b"other", b"shapes"]
    with pytest.raises(RuntimeError, match="checksum"):
        fixture_shapes.load()
    assert (answers, pauses) == ([b"shapes"], [])


def test_missing_shapes_fail_at_once(server):
    answers, pauses = server
    answers += [404, b"shapes"]
    with pytest.raises(HTTPError, match="404"):
        fixture_shapes.load()
    assert (answers, pauses) == ([b"shapes"], [])


def test_a_server_that_stays_down_is_named(server):
    answers, pauses = server
    answers += [503] * 6
    with pytest.raises(RuntimeError, match=r"not available. Tried 6 times: https://raw.*503"):
        fixture_shapes.load()
    assert (answers, pauses) == ([], list(fixture_shapes.PAUSES))


def test_a_downloaded_file_is_used_and_verified(server, tmp_path, monkeypatch):
    path = tmp_path / "shapes.ttl"
    monkeypatch.setenv(fixture_shapes.FILE_VARIABLE, str(path))
    path.write_bytes(b"shapes")
    assert fixture_shapes.load() == b"shapes"
    path.write_bytes(b"other")
    with pytest.raises(RuntimeError, match="checksum"):
        fixture_shapes.load()
