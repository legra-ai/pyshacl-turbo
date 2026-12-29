"""SHACL-JS functions that return an RDF term or a boolean.

pySHACL 0.40.2 uses the Python object that stands for the term in JavaScript, so its result has
an IRI such as ``LiteralNativeWrapper(...)``. The function's own term is right.
"""

import importlib.util

import pyshacl_turbo
import pytest
from rdflib import XSD, BNode, Graph, Literal, URIRef
from rdflib.namespace import SH

pytestmark = pytest.mark.skipif(
    importlib.util.find_spec("pyduktape2") is None, reason="pyduktape2 is not installed"
)
PREFIXES = """@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
ONE = Literal(1)
F = "<http://example.org/f>"
A, P, Q = (URIRef(f"http://example.org/{name}") for name in "apq")
NODE = 'TermFactory.namedNode("http://example.org/b")'

# In SPARQL: the value of a result. In a node expression: the object that a rule adds.
SPARQL = (
    f'sh:sparql [ sh:select "SELECT $this ?value WHERE {{ $this ?p ?o BIND({F}(?o) AS ?value) }}" ]'
)
RULE = (
    "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:q ; "
    f"sh:object [ {F} ( [ sh:path ex:p ] ) ] ] ; "
    "sh:property [ sh:path ex:q ; sh:maxLength 0 ; sh:nodeKind sh:BlankNodeOrLiteral ; "
    "sh:in ( ex:nothing ) ]"
)


def typed(text, datatype):
    return f'TermFactory.literal("{text}", TermFactory.namedNode("{datatype}"))'


def returned(script, shape, tmp_path, argument=ONE, datatype=None):
    file = tmp_path / "library.js"
    file.write_text(f"function f($x) {{ return {script}; }}")
    declared = f"sh:returnType xsd:{datatype} ;" if datatype else ""
    shapes = Graph().parse(
        data=f"""{PREFIXES}
        ex:f a sh:JSFunction ; {declared} sh:parameter [ sh:path ex:x ] ; sh:jsFunctionName "f" ;
            sh:jsLibrary [ sh:jsLibraryURL "{file.as_uri()}"^^xsd:anyURI ] .
        ex:S a sh:NodeShape ; sh:targetNode ex:a ; {shape} .""",
        format="turtle",
    )
    data = Graph()
    data.add((A, P, argument))
    _, report, _ = pyshacl_turbo.validate(data, shacl_graph=shapes, advanced=True, js=True)
    (value,) = set(report.objects(None, SH.value))
    return value


@pytest.mark.parametrize("shape", [SPARQL, RULE], ids=["sparql", "rule"])
@pytest.mark.parametrize(
    ("script", "expected"),
    [
        (NODE, URIRef("http://example.org/b")),
        ('TermFactory.literal("x", "en")', Literal("x", lang="en")),
        (typed("5", XSD.integer), Literal(5)),
        (typed("true", XSD.boolean), Literal(True)),
        (
            typed("x", XSD.string),
            Literal("x", datatype=XSD.string),
        ),
    ],
    ids=["iri", "language", "integer", "boolean", "string"],
)
def test_the_term_that_the_function_makes(script, expected, shape, tmp_path):
    value = returned(script, shape, tmp_path)
    assert type(value) is type(expected)
    assert value.eq(expected) if isinstance(value, Literal) else value == expected
    assert getattr(value, "language", None) == getattr(expected, "language", None)


@pytest.mark.parametrize("shape", [SPARQL, RULE], ids=["sparql", "rule"])
def test_a_blank_node_that_the_function_makes(shape, tmp_path):
    assert isinstance(returned('TermFactory.blankNode("b1")', shape, tmp_path), BNode)


@pytest.mark.parametrize("shape", [SPARQL, RULE], ids=["sparql", "rule"])
@pytest.mark.parametrize(
    "argument",
    [
        URIRef("http://example.org/b"),
        BNode("b1"),
        Literal("x", lang="en"),
        Literal(5),
        Literal("x"),
        Literal("05", datatype=XSD.integer, normalize=False),
    ],
    ids=["iri", "blank node", "language", "integer", "string", "leading zero"],
)
def test_the_argument_that_the_function_gives_back(argument, shape, tmp_path):
    value = returned("$x", shape, tmp_path, argument)
    assert type(value) is type(argument)
    if not isinstance(argument, BNode):
        assert value.n3() == argument.n3()


def test_a_blank_node_given_back_is_the_one_of_the_data(tmp_path):
    shape = (
        'sh:sparql [ sh:select "SELECT $this ?value WHERE '
        f'{{ $this ?p ?o FILTER(sameTerm({F}(?o), ?o)) BIND(1 AS ?value) }}" ]'
    )
    assert returned("$x", shape, tmp_path, BNode("b1")) == Literal(1)


@pytest.mark.parametrize("condition", [f"{F}(?o) = 1", f"{F}(?o) < 2", f"sameTerm({F}(?o), ?o)"])
def test_a_filter_uses_the_argument_that_the_function_gives_back(condition, tmp_path):
    shape = f'sh:sparql [ sh:select "SELECT $this WHERE {{ $this ?p ?o FILTER ({condition}) }}" ]'
    assert returned("$x", shape, tmp_path) == A
    other = shape.replace("= 1", "= 2").replace("< 2", "< 1").replace("sameTerm", "!sameTerm")
    with pytest.raises(ValueError, match="not enough values"):
        returned("$x", other, tmp_path)


@pytest.mark.parametrize("shape", [SPARQL, RULE], ids=["sparql", "rule"])
@pytest.mark.parametrize("datatype", [None, "boolean", "integer", "double", "string"])
@pytest.mark.parametrize("script", ["true", "false"])
def test_a_boolean_is_an_xsd_boolean(script, datatype, shape, tmp_path):
    """SHACL-JS, section 8.2: "If R is a Boolean: return an xsd:boolean literal with the given
    value as lexical form", whatever sh:returnType says. pySHACL gives "True" with that type.
    """
    value = returned(script, shape, tmp_path, datatype=datatype)
    assert (str(value), value.datatype) == (script, XSD.boolean)
