import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import RDF, SH
from test_compatibility import EX, compare, graph


@pytest.mark.parametrize("property_shape", [False, True])
def test_class_violation_default_message_matches_reference(property_shape):
    target = "sh:targetNode ex:s; sh:path ex:p" if property_shape else "sh:targetNode ex:value"
    shapes = graph(f"ex:S {target}; sh:class ex:Required.")
    _, report, _ = compare(graph("ex:s ex:p ex:value. ex:value a ex:Other."), shapes)
    assert list(report.objects(None, SH.resultMessage)) == [
        Literal("Value does not have class ex:Required")
    ]


def test_issue70_missing_geometry_class_is_a_real_violation():
    # Reduced from bad_test_070's remote shape/data: no Geometry type or
    # Point-to-Geometry subclass statement is supplied.
    prefixes = """@prefix geo: <http://www.opengis.net/ont/geosparql#>.
      @prefix sf: <http://www.opengis.net/ont/sf#>."""
    data = graph(
        prefixes + "ex:place a geo:Feature; geo:hasGeometry ex:point. ex:point a sf:Point."
    )
    shapes = graph(
        prefixes
        + """ex:S sh:targetClass geo:Feature; sh:property ex:P.
      ex:P sh:path geo:hasGeometry; sh:class geo:Geometry."""
    )
    assert not compare(data, shapes)[0]
    data.add((EX.point, RDF.type, URIRef("http://www.opengis.net/ont/geosparql#Geometry")))
    assert pyshacl.validate(data, shacl_graph=shapes)[0]
    assert turbo.validate(data, shacl_graph=shapes)[0]


def test_multiple_classes_report_the_complete_declared_class_set():
    shapes = graph("ex:S sh:targetNode ex:value; sh:class ex:A, ex:B.")
    _, report, _ = compare(graph("ex:value a ex:A."), shapes)
    assert set(report.objects(None, SH.resultMessage)) == {
        Literal("Value class is not in classes (ex:A, ex:B)")
    }


@pytest.mark.parametrize(
    ("binding", "expected"),
    [
        # pySHACL stringify_node binds sh with override=False, replace=False.
        ("@prefix shacl: <http://www.w3.org/ns/shacl#> .", "shacl:BlankNodeOrIRI"),
        ("@prefix sh: <urn:other#> .", "sh1:BlankNodeOrIRI"),
    ],
)
def test_node_kind_message_keeps_the_shapes_graphs_own_shacl_prefix(binding, expected):
    shacl = "http://www.w3.org/ns/shacl#"
    shapes = Graph(bind_namespaces="none").parse(
        data=f"""{binding}
        <urn:S> a <{shacl}NodeShape>; <{shacl}targetNode> <urn:s>;
          <{shacl}property> [ <{shacl}path> <urn:p>; <{shacl}nodeKind> <{shacl}BlankNodeOrIRI> ].""",
        format="turtle",
    )
    data = Graph().parse(data='<urn:s> <urn:p> "text".', format="turtle")
    _, report, text = compare(data, shapes)
    message = f"Value is not of Node Kind {expected}"
    assert list(report.objects(None, SH.resultMessage)) == [Literal(message)]
    assert pyshacl.validate(data, shacl_graph=shapes)[2] == text


@pytest.mark.parametrize("lexical", ["<b>", "<p>Hello</p>", "a &b c", "<table>a</table>"])
def test_html_literal_text_prints_a_value_only_when_html5rdf_parses_it_strictly(lexical):
    # pySHACL stringify_literal prints ' = value' only when RDFLib's strict
    # html5rdf parse produced literal.value.
    shapes = graph(
        f'ex:S sh:targetNode "{lexical}"^^<http://www.w3.org/1999/02/22-rdf-syntax-ns#HTML>;'
        " sh:nodeKind sh:IRI."
    )
    data = graph("")
    expected = pyshacl.validate(data, shacl_graph=shapes)[2]
    assert turbo.validate(data, shacl_graph=shapes)[2] == expected
