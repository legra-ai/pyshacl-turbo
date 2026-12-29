"""The datatype of a number or a text that a SHACL-JS function returns (SHACL-JS, section 8.2)."""

import importlib.util

import pyshacl_turbo
import pytest
from pyshacl_turbo._javascript_values import number_literal, text_literal
from rdflib import XSD, Graph, Literal, URIRef

A, P, Q = (URIRef(f"http://example.org/{name}") for name in "apq")
INFINITE = float("inf")
NAN = float("nan")


def exact(text, datatype):
    return Literal(text, datatype=datatype, normalize=False)


@pytest.mark.parametrize(
    ("number", "declared", "text", "datatype"),
    [
        (5, None, "5", XSD.integer),
        (5, XSD.integer, "5", XSD.integer),
        (5, XSD.double, "5", XSD.double),
        (5, XSD.string, "5", XSD.string),
        (1, XSD.boolean, "1", XSD.boolean),
        (5, XSD.boolean, "5", XSD.decimal),
        (5.5, None, "5.5", XSD.decimal),
        (5.5, XSD.integer, "5.5", XSD.decimal),
        (300, XSD.byte, "300", XSD.decimal),
        (-1, XSD.nonNegativeInteger, "-1", XSD.decimal),
        (1, XSD.negativeInteger, "1", XSD.decimal),
        (5, XSD.date, "5", XSD.decimal),
        (1e-7, None, "0.0000001", XSD.decimal),
        (1e-7, XSD.decimal, "0.0000001", XSD.decimal),
        (1e-7, XSD.double, "1e-07", XSD.double),
        (1e21, XSD.decimal, "1000000000000000000000", XSD.decimal),
        (INFINITE, XSD.double, "INF", XSD.double),
        (-INFINITE, XSD.float, "-INF", XSD.float),
        (NAN, XSD.double, "NaN", XSD.double),
        (5, A, "5", A),
    ],
)
def test_a_number_has_a_datatype_that_it_is_a_value_of(number, declared, text, datatype):
    assert number_literal(number, declared) == exact(text, datatype)


@pytest.mark.parametrize("number", [INFINITE, -INFINITE, NAN])
@pytest.mark.parametrize("declared", [None, XSD.decimal, XSD.integer, XSD.string])
def test_a_number_without_a_decimal_value_has_no_result(number, declared):
    assert number_literal(number, declared) is None


@pytest.mark.parametrize(
    ("text", "declared", "datatype"),
    [
        ("abc", None, None),
        ("abc", XSD.string, XSD.string),
        ("5", XSD.integer, XSD.integer),
        ("abc", XSD.integer, XSD.string),
        ("5", XSD.boolean, XSD.string),
        ("1e5", XSD.decimal, XSD.string),
        ("2026-12-29", XSD.date, XSD.date),
        ("tomorrow", XSD.date, XSD.string),
        ("abc", A, A),
    ],
)
def test_a_text_keeps_a_declared_datatype_that_it_is_a_value_of(text, declared, datatype):
    assert text_literal(text, declared) == exact(text, datatype)
    assert text_literal(text.encode(), declared) == exact(text, datatype)


@pytest.mark.skipif(
    importlib.util.find_spec("pyduktape2") is None, reason="pyduktape2 runs the JavaScript"
)
@pytest.mark.parametrize(
    ("script", "declared", "argument", "condition", "expected"),
    [
        # The argument is written as Python writes this number, which is no valid decimal.
        ("1e-7", "decimal", exact("1e-07", XSD.decimal), "{} < 1", exact("0.0000001", XSD.decimal)),
        ("1e-7", "decimal", Literal(5), "{} < 1", exact("0.0000001", XSD.decimal)),
        ("5.5", "integer", Literal(5), "{} > 5", exact("5.5", XSD.decimal)),
        ("true", "boolean", exact("True", XSD.boolean), "{}", Literal(True)),
        ("'abc'", "integer", Literal(5), "{} = 'abc'", exact("abc", XSD.string)),
        ("1/0", "decimal", Literal(5), "!BOUND(?none) && {}", None),
        # An argument that the function gives back stays as it is, also if it is not valid.
        ("$x", "boolean", exact("True", XSD.boolean), None, exact("True", XSD.boolean)),
        ("$x", "decimal", exact("1e-07", XSD.decimal), None, exact("1e-07", XSD.decimal)),
    ],
)
def test_a_filter_and_a_rule_use_the_literal(
    script, declared, argument, condition, expected, tmp_path
):
    file = tmp_path / "library.js"
    file.write_text(f"function f($x) {{ return {script}; }}")
    test = (condition or "false && {}").format("<http://example.org/f>(?v)")
    query = f"SELECT $this {{ $this <http://example.org/p> ?v FILTER({test}) }}"
    shapes = Graph().parse(
        data=f"""@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
        @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
        ex:f a sh:JSFunction ; sh:returnType xsd:{declared} ; sh:parameter [ sh:path ex:x ] ;
            sh:jsFunctionName "f" ;
            sh:jsLibrary [ sh:jsLibraryURL "{file.as_uri()}"^^xsd:anyURI ] .
        ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:sparql [ sh:select "{query}" ] ;
            sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:q ;
                sh:object [ ex:f ( [ sh:path ex:p ] ) ] ] .""",
        format="turtle",
    )
    data = Graph()
    data.add((A, P, argument))
    conforms, _, _ = pyshacl_turbo.validate(
        data, shacl_graph=shapes, advanced=True, js=True, inplace=True
    )
    assert conforms is (condition is None or expected is None)
    assert list(data.objects(A, Q)) == ([] if expected is None else [expected])
