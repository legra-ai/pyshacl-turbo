"""The local web server of the upstream suite answers as the real servers do."""

import importlib.util
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

import pytest

SPEC = importlib.util.spec_from_file_location(
    "local_web", Path(__file__).parent / "upstream_support/local_web.py"
)
local_web = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(local_web)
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
