"""Unsupported inference combinations reject without accepting caller mutations."""

import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal, Namespace

EX = Namespace("urn:inference-boundary:")
SHAPES = """@prefix sh:<http://www.w3.org/ns/shacl#>.
<urn:Shape> sh:targetNode <urn:inference-boundary:s>;
 sh:property [sh:path <urn:inference-boundary:p>;sh:minCount 1]."""


@pytest.mark.needs_original(reason="this error is for RDFLib graphs only")
def test_compiled_reference_graph_inference_rejects_without_mutation():
    data = Graph()
    data.bind("ex", EX)
    data.add((EX.s, EX.p, Literal("original")))
    shapes = Graph().parse(data=SHAPES, format="turtle")
    compiled = turbo.compile_shapes(shapes)
    before = set(data), tuple(data.namespaces()), set(shapes), tuple(shapes.namespaces())
    with pytest.raises(NotImplementedError, match="pre-inference requires a native source"):
        compiled.validate(data, inference="rdfs", inplace=True)
    assert before == (set(data), tuple(data.namespaces()), set(shapes), tuple(shapes.namespaces()))
