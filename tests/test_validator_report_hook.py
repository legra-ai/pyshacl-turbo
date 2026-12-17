"""``Validator.run`` builds its report through ``create_validation_report`` like pySHACL."""

from typing import ClassVar

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from rdflib import BNode, Graph, Literal, URIRef
from rdflib.compare import isomorphic
from rdflib.namespace import RDF, SH
from test_datagraph_contract import wrapped

PREFIXES = """
@prefix ex: <http://example.org/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""

CASES = {
    "core": (
        """ex:a a ex:C ; ex:p "x", 5, [ ex:z 1 ] . ex:b a ex:C . [ a ex:C ; ex:p "y" ] .""",
        """ex:S a sh:NodeShape ; sh:targetClass ex:C ;
            sh:property [ sh:path ex:p ; sh:datatype xsd:string ; sh:minCount 1 ] ;
            sh:property [ sh:path ( ex:p ex:q ) ; sh:minCount 1 ] .""",
    ),
    "severity-message": (
        """ex:a a ex:C ; ex:n 1, 2, 3 . ex:b a ex:C ; ex:n 7 .""",
        """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:severity sh:Warning ;
            sh:message "custom"@en ;
            sh:property [ sh:path ex:n ; sh:maxCount 1 ; sh:maxInclusive 5 ;
                          sh:severity sh:Info ] .""",
    ),
    "logical-details": (
        """ex:a a ex:C ; ex:p 1 . ex:b a ex:C ; ex:p "s" . ex:c a ex:C .""",
        """ex:T a sh:NodeShape ; sh:property [ sh:path ex:p ; sh:datatype xsd:string ] .
           ex:P1 sh:path ex:p ; sh:minCount 1 . ex:P2 sh:path ex:q ; sh:minCount 1 .
           ex:S a sh:NodeShape ; sh:targetClass ex:C ;
             sh:node ex:T ;
             sh:property ex:P1 ;
             sh:not [ sh:path ex:p ; sh:datatype xsd:string ] .""",
    ),
    "sparql": (
        """ex:a a ex:C ; ex:label "a" . ex:b a ex:C ; ex:label "b" .""",
        """ex:S a sh:NodeShape ; sh:targetClass ex:C ;
             sh:sparql [ a sh:SPARQLConstraint ;
               sh:message "Bad {?value} on {$this}" ;
               sh:select "SELECT $this ?value WHERE { $this <http://example.org/label> ?value }" ] .""",
    ),
    "conforms": ("""ex:a a ex:C .""", """ex:S a sh:NodeShape ; sh:targetClass ex:C ."""),
}


def graphs(case):
    data, shapes = CASES[case]
    return (
        Graph().parse(data=PREFIXES + data, format="turtle"),
        Graph().parse(data=PREFIXES + shapes, format="turtle"),
    )


def reference_runner(case, cls=pyshacl.Validator):
    data, shapes = graphs(case)
    return cls(ReferenceDataGraph.from_rdflib(data), shacl_graph=shapes)


def turbo_runner(case, cls=turbo.Validator):
    data, shapes = graphs(case)
    return cls(wrapped("pyshacl_turbo", data), shacl_graph=shapes)


def capturing(base):
    class Capturing(base):
        calls: ClassVar[list] = []

        @classmethod
        def create_validation_report(cls, sg, conforms, results):
            cls.calls.append((sg, conforms, list(results)))
            return super().create_validation_report(sg, conforms, results)

    return Capturing


def result_shape(result):
    """The comparable description of one result tuple, independent of blank node ids."""
    description, node, triples = result
    predicates = sorted(str(p) for s, p, _ in triples if s == node)
    sources = sorted(
        str(p) for s, p, o in triples if s == node and isinstance(o, tuple) and len(o) == 2
    )
    return description, tuple(predicates), tuple(sources)


@pytest.mark.parametrize("case", sorted(CASES))
def test_override_receives_reference_shaped_results(case):
    expected_cls, actual_cls = capturing(pyshacl.Validator), capturing(turbo.Validator)
    expected = reference_runner(case, expected_cls).run()
    actual = turbo_runner(case, actual_cls).run()
    assert len(actual_cls.calls) == len(expected_cls.calls) == 1
    (_, exp_conforms, exp_results), (act_sg, act_conforms, act_results) = (
        expected_cls.calls[0],
        actual_cls.calls[0],
    )
    assert isinstance(act_sg, turbo.ShapesGraph)
    assert act_conforms == exp_conforms == expected[0] == actual[0]
    assert sorted(result_shape(r) for r in act_results) == sorted(
        result_shape(r) for r in exp_results
    )
    assert actual[2] == expected[2]
    assert isomorphic(actual[1], expected[1])


@pytest.mark.parametrize("case", sorted(CASES))
def test_each_description_belongs_to_its_result(case):
    cls = capturing(turbo.Validator)
    turbo_runner(case, cls).run()
    _, _, results = cls.calls[0]
    for description, node, triples in results:
        own = [(p, o) for s, p, o in triples if s == node]
        messages = sorted(str(o) for p, o in own if p == SH.resultMessage)
        printed = sorted(
            line.removeprefix("\tMessage: ")
            for line in description.splitlines()
            if line.startswith("\tMessage: ")
        )
        assert printed == messages
        component = next(o for p, o in own if p == SH.sourceConstraintComponent)
        assert f"({component[1]}):" in description.splitlines()[0]
        focus = next(o for p, o in own if p == SH.focusNode)[1]
        if isinstance(focus, URIRef):
            assert f"\tFocus Node: ex:{focus.removeprefix('http://example.org/')}\n" in description


def test_default_report_equals_the_builder_over_the_delivered_results():
    for case in sorted(CASES):
        cls = capturing(turbo.Validator)
        conforms, report, text = turbo_runner(case, cls).run()
        sg, built_conforms, results = cls.calls[0]
        built_report, built_text = turbo.Validator.create_validation_report(
            sg, built_conforms, results
        )
        assert built_conforms == conforms
        assert built_text == text
        assert isomorphic(built_report, report)


def test_an_override_replaces_the_report():
    marker = Graph()
    marker.add((BNode(), RDF.type, URIRef("urn:custom")))

    class Custom(turbo.Validator):
        @classmethod
        def create_validation_report(cls, sg, conforms, results):
            kept = [r for r in results if "MinCountConstraintComponent" not in r[0]]
            return marker, f"{len(kept)} of {len(results)}"

    conforms, report, text = turbo_runner("core", Custom).run()
    assert conforms is False
    assert report is marker
    assert text == "2 of 6"


def test_an_override_can_filter_results_through_the_default_builder():
    class OnlyViolations(turbo.Validator):
        @classmethod
        def create_validation_report(cls, sg, conforms, results):
            kept = [r for r in results if "Constraint Violation" in r[0]]
            return super().create_validation_report(sg, not kept, kept)

    conforms, report, text = turbo_runner("severity-message", OnlyViolations).run()
    # Like pySHACL, run() returns the validation outcome, not the override's header.
    assert conforms is False
    assert text == "Validation Report\nConforms: True\n"
    assert (None, SH.result, None) not in report


def test_make_executor_override_drives_the_run():
    class FirstOnly(turbo.Validator):
        def make_executor(self):
            executor = super().make_executor()
            executor.abort_on_first = True
            return executor

    class FirstOnlyReference(pyshacl.Validator):
        def make_executor(self):
            executor = super().make_executor()
            executor.abort_on_first = True
            return executor

    expected_cls = FirstOnlyReference
    actual = turbo_runner("core", FirstOnly).run()
    expected = reference_runner("core", expected_cls).run()
    assert actual[0] == expected[0] is False
    assert actual[2].count("Constraint Violation") == expected[2].count("Constraint Violation")


def test_literal_values_reach_the_override_unchanged():
    cls = capturing(turbo.Validator)
    turbo_runner("severity-message", cls).run()
    values = [
        o[1]
        for _, _, results in cls.calls
        for _, node, triples in results
        for s, p, o in triples
        if s == node and p == SH.value
    ]
    assert Literal(7) in values


def test_literal_focus_nodes_pair_with_their_own_descriptions():
    data = Graph()
    shapes = Graph().parse(
        data=PREFIXES
        + """ex:S a sh:NodeShape ; sh:minInclusive "2003-01-01T00:00:00"^^xsd:dateTime ;
            sh:targetNode "2002-10-09T12:00:00-05:00"^^xsd:dateTime ,
                          "2002-10-10T12:00:00"^^xsd:dateTime , "Hello" .""",
        format="turtle",
    )
    cls = capturing(turbo.Validator)
    cls(wrapped("pyshacl_turbo", data), shacl_graph=shapes).run()
    _, _, results = cls.calls[0]
    assert len(results) == 3
    for description, node, triples in results:
        focus = next(o for s, p, o in triples if s == node and p == SH.focusNode)[1]
        assert f'\tFocus Node: Literal("{focus}"' in description
