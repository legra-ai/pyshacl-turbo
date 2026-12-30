"""Native report text is split per result and paired with the result it describes."""

import pytest
from pyshacl_turbo._results import Description, NativeResults, Renderer
from rdflib import BNode, Graph, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import RDF, SH, XSD

EX = "http://example.org/"
COMPONENT = SH.DatatypeConstraintComponent
HEADER = f"Constraint Violation in DatatypeConstraintComponent ({COMPONENT}):\n"


def description(focus, message="bad", value=None):
    text = HEADER + f"\tSeverity: sh:Violation\n\tSource Shape: ex:S\n\tFocus Node: {focus}\n"
    if value is not None:
        text += f"\tValue Node: {value}\n"
    return text + f"\tMessage: {message}\n"


def report(*results):
    graph = Graph()
    graph.bind("ex", EX)
    root = BNode()
    graph.add((root, RDF.type, SH.ValidationReport))
    graph.add((root, SH.conforms, Literal(not results)))
    nodes = []
    for focus, message, value in results:
        node = BNode()
        nodes.append(node)
        graph.add((root, SH.result, node))
        graph.add((node, SH.sourceConstraintComponent, COMPONENT))
        graph.add((node, SH.sourceShape, URIRef(EX + "S")))
        graph.add((node, SH.focusNode, focus))
        graph.add((node, SH.resultMessage, Literal(message)))
        if value is not None:
            graph.add((node, SH.value, value))
    return graph, nodes


def text(*descriptions):
    body = "".join(sorted(descriptions))
    head = f"Validation Report\nConforms: {not descriptions}\n"
    return head + (f"Results ({len(descriptions)}):\n" if descriptions else "") + body


def test_a_conforming_report_has_no_results():
    graph, _ = report()
    assert NativeResults(graph, text(), (graph,)).results() == []


def test_description_count_must_match_the_result_count():
    graph, _ = report((URIRef(EX + "a"), "bad", None))
    with pytest.raises(RuntimeError, match="1 results but 0 descriptions"):
        NativeResults(graph, "Validation Report\nConforms: False\n", (graph,)).results()


def test_every_result_needs_a_description_of_its_component_and_messages():
    graph, _ = report((URIRef(EX + "a"), "bad", None))
    with pytest.raises(RuntimeError, match="has no description"):
        NativeResults(graph, text(description("ex:a", "other")), (graph,)).results()


def test_results_pair_by_focus_and_then_by_value():
    a, b = URIRef(EX + "a"), URIRef(EX + "b")
    graph, nodes = report((a, "bad", Literal(1)), (a, "bad", Literal(2)), (b, "bad", None))
    rendered = [
        description("ex:a", value='Literal("1", datatype=xsd:integer)'),
        description("ex:a", value='Literal("2", datatype=xsd:integer)'),
        description("ex:b"),
    ]
    paired = {
        node: desc for desc, node, _ in NativeResults(graph, text(*rendered), (graph,)).results()
    }
    assert paired == dict(zip(nodes, rendered, strict=True))


@pytest.mark.needs_original(reason="needs the order of an RDFLib graph")
def test_an_unrenderable_focus_falls_back_to_the_closest_description():
    graph, nodes = report((URIRef(EX + "a"), "bad", Literal(1)), (URIRef(EX + "b"), "bad", None))
    rendered = [
        description("?", value='Literal("1", datatype=xsd:integer)'),
        description("??"),
    ]
    paired = {
        node: desc for desc, node, _ in NativeResults(graph, text(*rendered), (graph,)).results()
    }
    assert paired == dict(zip(nodes, rendered, strict=True))


def test_details_are_part_of_the_result_triples():
    graph, (node,) = report((URIRef(EX + "a"), "bad", None))
    detail = BNode()
    graph.add((node, SH.detail, detail))
    graph.add((detail, SH.focusNode, URIRef(EX + "a")))
    ((_, _, triples),) = NativeResults(graph, text(description("ex:a")), (graph,)).results()
    assert (node, SH.detail, detail) in triples
    assert (detail, SH.focusNode, (graph, URIRef(EX + "a"))) in triples


def test_renderings_follow_the_reference_stringification():
    graph = Graph()
    graph.bind("ex", EX)
    renderer = Renderer(graph, (graph,))
    html = Literal("<b>x</b>", datatype=RDF.HTML)
    assert renderer.literal(html, renderer.managers[0]).startswith(
        'Literal("<b>x</b>" = <xml.dom.minidom.DocumentFragment, datatype=rdf:HTML'
    )
    assert renderer.literal(Literal("x", lang="en"), renderer.managers[0]) == (
        'Literal("x", lang=en)'
    )
    dated = Literal("2002-10-10T12:00:00", datatype=XSD.dateTime)
    assert {
        'Literal("2002-10-10T12:00:00", datatype=xsd:dateTime)',
        'Literal("2002-10-10T12:00:00" = 2002-10-10 12:00:00, datatype=xsd:dateTime)',
    } <= renderer.candidates(dated)
    assert renderer.candidates(dated) is renderer.candidates(dated)
    assert renderer.candidates(URIRef("urn:has space")) == {"urn:has space"}

    empty, listed, nested = BNode(), BNode(), BNode()
    Collection(graph, listed, [URIRef(EX + "p"), Literal("q")])
    graph.add((nested, URIRef(EX + "a"), Literal("1")))
    graph.add((nested, URIRef(EX + "a"), URIRef(EX + "z")))
    graph.add((nested, URIRef(EX + "b"), empty))
    manager = renderer.managers[0]
    assert renderer.render(empty, manager, 0) == "[ ]"
    assert renderer.render(listed, manager, 0) == '( ex:p Literal("q") )'
    assert renderer.render(nested, manager, 0) == '[ ex:a Literal("1"), ex:z ; ex:b [ ] ]'
    assert renderer.blank(nested, manager, 12) == "<http://recursion.too.deep>"


def test_description_fields_ignore_nested_detail_lines():
    nested = description("ex:a") + "\tDetails:\n\t\tFocus Node: ex:b\n"
    (parsed,) = Description.split(text(nested))
    assert parsed.text == nested
    assert parsed.fields["Focus Node"] == "ex:a"
    assert parsed.component == str(COMPONENT)
    assert parsed.messages == ("bad",)
