"""Inference with shapes that call JavaScript or Python: a right answer or a clear error.

What they get has no place for facts about literals, so violations were missed without a
word. A shape that calls neither gets the same answer as in pySHACL, whatever else the
shapes graph declares or registers.
"""

import pyoxigraph
import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl_turbo._callbacks import has_literals
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import RDF, SH, BNode, Dataset, Graph, Literal, URIRef
from rdflib.compare import isomorphic
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

GRAPHS = {
    "rdflib-graph": Graph,
    "rdflib-dataset": Dataset,
    "native-graph": NativeGraph,
    "native-dataset": NativeDataset,
}
KINDS = ["text", "pyoxigraph", *GRAPHS]
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
SCHEMA = PREFIXES + "ex:Low rdfs:subClassOf ex:C . ex:p rdfs:range ex:Val .\n"
LITERAL = PREFIXES + 'ex:a a ex:Low ; ex:p "x" .\n'
NO_LITERAL = PREFIXES + "ex:a a ex:Low ; ex:p ex:b .\n"
VALUE = PREFIXES + "ex:V a sh:NodeShape ; sh:targetClass ex:Val ; sh:nodeKind sh:IRI .\n"
FUNCTION = """ex:S a sh:NodeShape ; sh:targetClass ex:C ;
  sh:expression [ ex:f ( sh:this ) ] .\n"""
RULE = """ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
  sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] .\n"""
CONSTRAINT = """sh:js [ a sh:JSConstraint ; sh:jsFunctionName "bad" ;
  sh:jsLibrary [ sh:jsLibraryURL "%s"^^xsd:anyURI ] ]"""
MESSAGE = r"Inference \(rdfs\) is not supported yet when validation has to call "
PYTHON = MESSAGE + r"what is registered in Python as http://e/f and the data has literals"
JS = MESSAGE + r"JavaScript and the data has literals"


def _data(kind, text):
    if kind == "text":
        return text
    if kind == "pyoxigraph":
        store = pyoxigraph.Store()
        store.load(text.encode(), format=pyoxigraph.RdfFormat.TURTLE)
        return store
    return GRAPHS[kind]().parse(data=text, format="turtle")


def _registered(engine, shapes, calls=None):
    """A shapes graph with a Python function that says that nothing is right."""

    def function(data, node):
        if calls is not None:
            calls.append(node)
        return Literal(False)

    graph = engine.ShapesGraph(Graph().parse(data=shapes, format="turtle"))
    graph.add_shacl_function("http://e/f", function, (False,))
    return graph


def _same(outcome, expected):
    assert outcome[0] is expected[0]
    assert isomorphic(outcome[1], expected[1])


def _reference(text, shapes, *, registered=False, **options):
    options = {"inference": "rdfs", "advanced": True, **options}
    if not registered:
        return pyshacl.validate(text, shacl_graph=shapes, **options)
    data = Graph().parse(data=text, format="turtle")
    graph = Graph().parse(data=shapes, format="turtle")
    validator = pyshacl.Validator(
        ReferenceDataGraph.from_rdflib(data), shacl_graph=graph, options=options
    )
    validator.shacl_graph = _registered(pyshacl, shapes)
    return validator.run()


def _made_by_the_rule(result):
    result = getattr(result, "impl", result)
    rows = list(result.quads() if result.context_aware else result)
    assert [row[2] for row in rows if row[1] == URIRef("http://e/made")] == [Literal(False)]
    assert not [row for row in rows if isinstance(row[0], Literal)]


@pytest.mark.parametrize("operation", ["validate", "shacl_rules"])
@pytest.mark.parametrize("kind", KINDS)
def test_a_function_in_python_with_literals_is_an_error(kind, operation):
    calls = []
    options = {"inference": "rdfs", "advanced": True}
    shapes = _registered(turbo, VALUE + FUNCTION + RULE, calls)
    data = _data(kind, LITERAL + SCHEMA)
    if operation == "shacl_rules":
        # The shape that looks at literals is no rule.
        _made_by_the_rule(turbo.shacl_rules(data, shacl_graph=shapes, **options))
        assert calls == [URIRef("http://e/a")]
        return
    with pytest.raises(NotImplementedError, match=PYTHON):
        turbo.validate(data, shacl_graph=shapes, **options)
    assert not calls


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("kind", KINDS)
def test_a_function_in_python_without_literals_runs(kind, inplace):
    calls = []
    shapes = _registered(turbo, VALUE + FUNCTION, calls)
    data = _data(kind, NO_LITERAL + SCHEMA)
    outcome = turbo.validate(
        data, shacl_graph=shapes, inference="rdfs", advanced=True, inplace=inplace
    )
    assert calls == [URIRef("http://e/a")]
    _same(outcome, _reference(NO_LITERAL + SCHEMA, VALUE + FUNCTION, registered=True))
    assert outcome[0] is False
    if kind in GRAPHS:
        rows = data.quads() if data.context_aware else data
        inferred = (URIRef("http://e/a"), RDF.type, URIRef("http://e/C"))
        assert (inferred in {tuple(row)[:3] for row in rows}) is inplace


@pytest.mark.parametrize("kind", KINDS)
def test_rules_run_beside_a_function_in_python_without_literals(kind):
    rule = """ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
      sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] ."""
    shapes = _registered(turbo, PREFIXES + rule)
    data = _data(kind, NO_LITERAL)
    options = {"shacl_graph": shapes, "ont_graph": SCHEMA, "inference": "rdfs"}
    result = turbo.shacl_rules(data, **options)
    result = getattr(result, "impl", result)
    rows = result.quads() if result.context_aware else result
    assert [row[2] for row in rows if row[1] == URIRef("http://e/made")] == [Literal(False)]


@pytest.mark.parametrize("kind", KINDS)
def test_a_literal_of_the_ontology_counts(kind):
    ontology = SCHEMA + 'ex:p rdfs:label "p" . rdfs:label rdfs:range ex:Val .'
    options = {"inference": "rdfs", "advanced": True, "ont_graph": ontology}
    shapes = _registered(turbo, VALUE + FUNCTION)
    with pytest.raises(NotImplementedError, match=MESSAGE):
        turbo.validate(_data(kind, NO_LITERAL), shacl_graph=shapes, **options)
    options["ont_graph"] = SCHEMA
    assert turbo.validate(_data(kind, NO_LITERAL), shacl_graph=shapes, **options)[0] is False


@pytest.mark.parametrize("kind", KINDS)
def test_a_function_that_no_shape_calls_changes_nothing(kind):
    sparql = """ex:Q a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:select
      "SELECT $this ?value WHERE { $this <http://e/p> ?value . ?value a <http://e/Val> }" ] ."""
    shapes = VALUE + sparql
    outcome = turbo.validate(
        _data(kind, LITERAL + SCHEMA),
        shacl_graph=_registered(turbo, shapes),
        inference="rdfs",
        advanced=True,
    )
    _same(outcome, _reference(LITERAL + SCHEMA, shapes))
    assert len(list(outcome[1].objects(None, SH.result))) == 2


@pytest.mark.parametrize("used", [False, True])
@pytest.mark.parametrize("kind", KINDS)
def test_a_target_type_in_python(kind, used):
    target = "ex:T a sh:NodeShape ; sh:target [ a ex:Type ] ; sh:nodeKind sh:IRI ." if used else ""
    shapes = turbo.ShapesGraph(Graph().parse(data=VALUE + target, format="turtle"))
    shapes.add_shacl_target_type("http://e/Type", object())
    options = {"shacl_graph": shapes, "inference": "rdfs", "advanced": True}
    data = _data(kind, LITERAL + SCHEMA)
    if used:
        with pytest.raises(NotImplementedError, match=MESSAGE):
            turbo.validate(data, **options)
    else:
        _same(turbo.validate(data, **options), _reference(LITERAL + SCHEMA, VALUE))


JAVASCRIPT = {
    "declared": 'ex:J a sh:JSFunction ; sh:jsFunctionName "bad" .',
    "deactivated": "ex:J a sh:NodeShape ; sh:deactivated true ; sh:targetClass ex:C ; %s .",
    "called": """ex:j a sh:JSFunction ; sh:returnType xsd:boolean ; sh:parameter [ sh:path ex:value ] ; sh:jsFunctionName "bad" .
      ex:J a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:select
      "SELECT $this WHERE { FILTER(<http://e/j>($this)) }" ] .""",
    "used": "ex:J a sh:NodeShape ; sh:targetClass ex:C ; %s .",
    "blank": """ex:J a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ;
      sh:maxCount 0 ; sh:message "none" ; %s ] .""",
}


def _javascript(name, library="file:///none.js"):
    text = JAVASCRIPT[name]
    if name == "called":
        link = f'sh:jsLibrary [ sh:jsLibraryURL "{library}"^^xsd:anyURI ] ; sh:jsFunctionName'
        text = text.replace("sh:jsFunctionName", link)
    return VALUE + (text % (CONSTRAINT % library) if "%s" in text else text)


@pytest.mark.parametrize("use_shapes", [None, ["http://e/V", "http://e/J"]])
@pytest.mark.parametrize("name", JAVASCRIPT)
@pytest.mark.parametrize("kind", KINDS)
def test_javascript_that_is_not_run_changes_nothing(kind, name, use_shapes):
    shapes = _javascript(name)
    source = Graph().parse(data=shapes, format="turtle")
    before = set(source.triples((None, SH.js, None)))
    options = {"inference": "rdfs", "advanced": True, "use_shapes": use_shapes}
    outcome = turbo.validate(_data(kind, LITERAL + SCHEMA), shacl_graph=source, **options)
    _same(outcome, _reference(LITERAL + SCHEMA, shapes, use_shapes=use_shapes))
    assert outcome[0] is False
    if name == "blank":
        assert "sh:js [" in outcome[2]
    assert set(source.triples((None, SH.js, None))) == before


@pytest.mark.parametrize("kind", KINDS)
def test_a_validator_in_javascript_that_is_not_run(kind):
    component = """ex:Comp a sh:ConstraintComponent ; sh:parameter [ sh:path ex:q ] ;
      sh:validator [ a sh:JSValidator ; sh:jsFunctionName "bad" ] ."""
    options = {"inference": "rdfs", "advanced": True}
    data = _data(kind, LITERAL + SCHEMA)
    _same(
        turbo.validate(data, shacl_graph=VALUE + component, **options),
        _reference(LITERAL + SCHEMA, VALUE + component),
    )
    used = component + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; ex:q 1 ."
    # pySHACL refuses such a component too, with its own error.
    with pytest.raises(NotImplementedError, match=MESSAGE):
        turbo.validate(data, shacl_graph=VALUE + used, **options)


@pytest.mark.parametrize("name", JAVASCRIPT)
@pytest.mark.parametrize("text", [LITERAL, NO_LITERAL], ids=["literals", "no-literals"])
@pytest.mark.parametrize("kind", KINDS)
def test_javascript_that_is_run(kind, text, name, tmp_path):
    pytest.importorskip("pyduktape2")
    library = tmp_path / "bad.js"
    library.write_text("function bad(value) { return false; }")
    shapes = _javascript(name, library.as_uri())
    options = {"shacl_graph": shapes, "inference": "rdfs", "advanced": True, "js": True}
    data = _data(kind, text + SCHEMA)
    if text is LITERAL and name in ("called", "used", "blank"):
        with pytest.raises(NotImplementedError, match=JS):
            turbo.validate(data, **options)
    else:
        _same(turbo.validate(data, **options), _reference(text + SCHEMA, shapes, js=True))


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("kind", GRAPHS)
def test_a_validator_object_gives_the_same_error(kind, ontology):
    def run(text):
        validator = turbo.Validator(
            DataGraph.from_rdflib(_data(kind, text if ontology else text + SCHEMA)),
            shacl_graph=Graph().parse(data=VALUE + FUNCTION, format="turtle"),
            ont_graph=Graph().parse(data=SCHEMA, format="turtle") if ontology else None,
            options={"inference": "rdfs", "advanced": True},
        )
        validator.shacl_graph.add_shacl_function(
            "http://e/f", lambda data, node: Literal(False), (False,)
        )
        return validator.run()

    with pytest.raises(NotImplementedError, match=MESSAGE):
        run(LITERAL)
    assert run(NO_LITERAL)[0] is False


@pytest.mark.parametrize("kind", ["native-graph", "native-dataset"])
def test_compiled_shapes_need_no_callbacks(kind):
    data = _data(kind, LITERAL + SCHEMA)
    unused = turbo.CompiledShapes(_registered(turbo, VALUE), advanced=True)
    _same(unused.validate(data, inference="rdfs"), _reference(LITERAL + SCHEMA, VALUE))
    hidden = turbo.CompiledShapes(_javascript("used"), advanced=True)
    _same(
        hidden.validate(data, inference="rdfs"),
        _reference(LITERAL + SCHEMA, _javascript("used")),
    )
    used = turbo.CompiledShapes(_registered(turbo, VALUE + FUNCTION + RULE), advanced=True)
    for method in (used.validate, used.shacl_rules):
        with pytest.raises(NotImplementedError, match=MESSAGE):
            method(data, inference="rdfs")


def test_a_native_store_with_a_function_in_python_is_an_error():
    store = _data("native-dataset", NO_LITERAL + SCHEMA).store.backend
    shapes = _registered(turbo, VALUE + FUNCTION + RULE)
    with pytest.raises(NotImplementedError, match=MESSAGE):
        turbo.validate(store, shacl_graph=shapes, inference="rdfs", advanced=True)


def test_reading_stops_at_the_first_literal():
    read = []

    class Counted(Graph):
        def __iter__(self):
            for number in range(1000):
                read.append(number)
                yield BNode(), URIRef("http://e/p"), Literal(number)

    assert has_literals(Counted())
    assert read == [0]


@pytest.mark.parametrize(
    "text", ['<http://e/a> <http://e/p> <<( <http://e/a> <http://e/p> "x" )>> .']
)
def test_a_literal_inside_a_triple_term_counts(text):
    store = pyoxigraph.Store()
    store.load(text.encode(), format=pyoxigraph.RdfFormat.N_TRIPLES)
    assert has_literals(store)


@pytest.mark.parametrize("kind", KINDS)
def test_a_constraint_component_in_python_is_an_error(kind):
    component = "ex:Comp a sh:ConstraintComponent ; sh:parameter [ sh:path ex:q ] ."
    used = component + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; ex:q 1 ."
    with pytest.raises(pyshacl.errors.ConstraintLoadError):
        _reference(LITERAL + SCHEMA, VALUE + used)
    with pytest.raises(turbo.errors.ConstraintLoadError):
        turbo.validate(_data(kind, LITERAL + SCHEMA), shacl_graph=VALUE + used, inference="rdfs")


def test_the_error_names_what_a_selection_calls():
    options = {"inference": "rdfs", "advanced": True, "use_shapes": ["http://e/S"]}
    shapes = _registered(turbo, VALUE + FUNCTION)
    sees = _registered(
        turbo,
        VALUE
        + FUNCTION.replace(
            "] .",
            "] ; sh:property [ sh:path "
            "( ex:p <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ) ; sh:maxCount 0 ] .",
        ),
    )
    with pytest.raises(NotImplementedError, match=PYTHON):
        turbo.validate(LITERAL + SCHEMA, shacl_graph=sees, **options)
    # The shape for literals isn't selected.
    assert turbo.validate(LITERAL + SCHEMA, shacl_graph=shapes, **options)[0] is False
    component = "ex:Comp a sh:ConstraintComponent ; sh:parameter [ sh:path ex:q ] ."
    used = component + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; ex:q 1 ."
    with pytest.raises(turbo.errors.ConstraintLoadError):
        turbo.validate(LITERAL + SCHEMA, shacl_graph=VALUE + used, **options)


@pytest.mark.parametrize("operation", ["validate", "shacl_rules"])
@pytest.mark.parametrize("kind", GRAPHS)
def test_a_wrapped_graph_gives_the_same(kind, operation):
    options = {"inference": "rdfs", "advanced": True}
    shapes = _registered(turbo, VALUE + FUNCTION + RULE)
    data = DataGraph.from_rdflib(_data(kind, LITERAL + SCHEMA))
    if operation == "shacl_rules":
        _made_by_the_rule(turbo.shacl_rules(data, shacl_graph=shapes, **options))
    else:
        with pytest.raises(NotImplementedError, match=PYTHON):
            turbo.validate(data, shacl_graph=shapes, **options)
    data = DataGraph.from_rdflib(_data(kind, NO_LITERAL + SCHEMA))
    outcome = getattr(turbo, operation)(data, shacl_graph=shapes, **options)
    assert operation == "shacl_rules" or outcome[0] is False


SPARQL_FUNCTION = """ex:f a sh:SPARQLFunction ; sh:parameter [ sh:path ex:value ] ;
  sh:ask "ASK { FILTER NOT EXISTS { $value a <http://e/Val> } }" .\n"""
SPARQL_CALLS = {
    "expression": """ex:S a sh:NodeShape ; sh:targetClass ex:Val ;
      sh:expression [ ex:f ( sh:this ) ] . ex:G a sh:NodeShape .""",
    "path": """ex:S a sh:NodeShape ; sh:targetNode ex:a ;
      sh:expression [ ex:f ( [ sh:path ex:p ] ) ] . ex:G a sh:NodeShape .""",
    "rule": """ex:S a sh:NodeShape ; sh:targetClass ex:Val ; sh:rule [ a sh:TripleRule ;
      sh:subject ex:g ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] .
      ex:G a sh:NodeShape ; sh:targetNode ex:g ; sh:property [ sh:path ex:made ;
      sh:maxCount 0 ; sh:message "made" ] .""",
}


@pytest.mark.parametrize("extra", ["", JAVASCRIPT["used"] % (CONSTRAINT % "file:///none.js")])
@pytest.mark.parametrize("use_shapes", [None, ["http://e/S", "http://e/G"]])
@pytest.mark.parametrize("place", SPARQL_CALLS)
@pytest.mark.parametrize("text", [LITERAL, NO_LITERAL], ids=["literals", "no-literals"])
@pytest.mark.parametrize("kind", KINDS)
def test_a_function_in_sparql_is_no_callback(kind, text, place, use_shapes, extra):
    shapes = PREFIXES + SPARQL_FUNCTION + SPARQL_CALLS[place] + extra
    options = {"use_shapes": use_shapes}
    outcome = turbo.validate(
        _data(kind, text + SCHEMA), shacl_graph=shapes, inference="rdfs", advanced=True, **options
    )
    expected = _reference(text + SCHEMA, shapes, **options)
    assert outcome[0] is expected[0] is False
    assert len(set(outcome[1].subjects(RDF.type, SH.ValidationResult))) == len(
        set(expected[1].subjects(RDF.type, SH.ValidationResult))
    )


@pytest.mark.parametrize("target", ["sh:targetClass ex:C", "sh:targetNode ex:a"])
@pytest.mark.parametrize("kind", KINDS)
def test_a_function_that_nothing_declares_is_the_error_of_pyshacl(kind, target):
    shapes = VALUE + FUNCTION.replace("sh:targetClass ex:C", target)
    with pytest.raises(pyshacl.errors.ReportableRuntimeError, match="was not defined"):
        _reference(LITERAL + SCHEMA, shapes)
    with pytest.raises(turbo.errors.ReportableRuntimeError, match="was not defined"):
        turbo.validate(
            _data(kind, LITERAL + SCHEMA), shacl_graph=shapes, inference="rdfs", advanced=True
        )


@pytest.mark.parametrize("kind", KINDS)
def test_a_target_type_that_nothing_defines_is_an_error(kind):
    target = """ex:T rdfs:subClassOf sh:Target .
      ex:S a sh:NodeShape ; sh:target [ a ex:T ] ; sh:nodeKind sh:Literal ."""
    options = {"shacl_graph": VALUE + target, "inference": "rdfs", "advanced": True}
    with pytest.raises(turbo.errors.ShapeLoadError, match="match a TargetType"):
        turbo.validate(_data(kind, LITERAL + SCHEMA), **options)


@pytest.mark.parametrize("text", [LITERAL, NO_LITERAL], ids=["literals", "no-literals"])
@pytest.mark.parametrize("kind", KINDS)
def test_rules_run_beside_a_target_type_that_nothing_defines(kind, text):
    """Only the shapes that have a rule look for their targets."""
    shapes = """ex:T rdfs:subClassOf sh:Target .
      ex:S a sh:NodeShape ; sh:target [ a ex:T ] ; sh:nodeKind sh:Literal .
      ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
        sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:x ] ."""
    options = {"shacl_graph": PREFIXES + shapes, "inference": "rdfs", "advanced": True}
    made = URIRef("http://e/made")

    def subjects(result):
        result = getattr(result, "impl", result)
        if isinstance(result, str):
            result = Graph().parse(data=result, format="turtle")
        rows = result.quads() if result.context_aware else result
        return [str(row[0]) for row in rows if row[1] == made]

    result = turbo.shacl_rules(_data(kind, text + SCHEMA), **options)
    assert subjects(result) == ["http://e/a"]
    assert subjects(pyshacl.shacl_rules(_data("rdflib-graph", text + SCHEMA), **options)) == [
        "http://e/a"
    ]


IDLE = {
    "constraint": "ex:J a sh:NodeShape ; sh:targetClass ex:C ; %s .",
    "rule": """ex:J a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:JSRule ;
      sh:deactivated true ; sh:jsFunctionName "bad" ] .""",
    "comment": 'ex:V rdfs:comment "Uses ex:j(?value), <http://e/j>." .',
    "message": 'ex:V sh:message "See http://e/j" .',
    "link": "ex:V rdfs:seeAlso ex:j .",
}


@pytest.mark.parametrize("use_shapes", [None, ["http://e/V"]])
@pytest.mark.parametrize("name", IDLE)
@pytest.mark.parametrize("kind", KINDS)
def test_javascript_that_nothing_runs_is_no_callback(kind, name, use_shapes):
    pytest.importorskip("pyduktape2")
    shapes = IDLE[name]
    if name == "constraint":
        constraint = CONSTRAINT % "file:///none.js"
        shapes %= constraint.replace("sh:JSConstraint ;", "sh:JSConstraint ; sh:deactivated true ;")
    elif name != "rule":
        shapes += ' ex:j a sh:JSFunction ; sh:jsFunctionName "bad" .'
    options = {"inference": "rdfs", "advanced": True, "use_shapes": use_shapes}
    data = _data(kind, LITERAL + SCHEMA)
    outcome = turbo.validate(data, shacl_graph=VALUE + shapes, js=True, **options)
    # pySHACL runs the deactivated constraint, so its result without that shape counts.
    expected = VALUE if name == "constraint" else VALUE + shapes
    _same(outcome, _reference(LITERAL + SCHEMA, expected, js=True, **options))
    assert outcome[0] is False


def test_the_report_describes_a_shape_with_deactivated_javascript():
    pytest.importorskip("pyduktape2")
    shapes = """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:property [ sh:path ex:p ;
      sh:maxCount 0 ; sh:js [ a sh:JSConstraint ; sh:deactivated true ; sh:jsFunctionName "bad" ] ;
      sh:rule [ a sh:JSRule ; sh:deactivated true ; sh:jsFunctionName "bad" ] ] ."""
    options = {"shacl_graph": PREFIXES + shapes, "inference": "rdfs", "advanced": True}
    _, report, text = turbo.validate(LITERAL, js=True, **options)
    assert "sh:js [" in text
    assert "sh:rule [" in text
    assert len(list(report.triples((None, SH.js, None)))) == 1
    assert len(list(report.triples((None, SH.rule, None)))) == 1


@pytest.mark.parametrize(
    "extra",
    [
        "ex:N sh:deactivated true .",
        'ex:S sh:sparql [ sh:select "SELECT $this WHERE { FILTER(<http://e/j>($this)) }" ] .',
    ],
    ids=["sh:node", "query"],
)
def test_javascript_that_runs_elsewhere_stays_an_error(extra):
    pytest.importorskip("pyduktape2")
    shapes = f"""ex:j a sh:JSFunction ; sh:jsFunctionName "bad" ; rdfs:comment "ex:j(1)" .
      ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:node ex:N ; {CONSTRAINT % "file:///n.js"} .
      ex:N a sh:NodeShape ; sh:js [ a sh:JSConstraint ; sh:deactivated true ] . {extra}"""
    with pytest.raises(NotImplementedError, match=JS):
        turbo.validate(
            LITERAL + SCHEMA, shacl_graph=VALUE + shapes, inference="rdfs", advanced=True, js=True
        )


@pytest.mark.parametrize(
    ("deactivated", "conforms"), [("true", True), ("false", False)], ids=["true", "false"]
)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_deactivated_constraint_in_javascript_has_no_results(
    deactivated, conforms, inference, tmp_path
):
    """ "There are no validation results if the JavaScript-based constraint has true as a value
    for the property sh:deactivated" (SHACL-JS, 6.2). pySHACL runs it."""
    pytest.importorskip("pyduktape2")
    library = tmp_path / "bad.js"
    library.write_text("function bad(value) { return false; }")
    constraint = (CONSTRAINT % library.as_uri())[:-1] + f"; sh:deactivated {deactivated} ]"
    shapes = PREFIXES + f"ex:S a sh:NodeShape ; sh:targetClass ex:C ; {constraint} ."
    options = {"shacl_graph": shapes, "inference": inference, "js": True}
    data = NO_LITERAL + SCHEMA + "ex:a a ex:C ."
    assert turbo.validate(data, **options)[0] is conforms


@pytest.mark.parametrize("kind", KINDS)
def test_a_node_expression_calls_javascript(kind, tmp_path):
    pytest.importorskip("pyduktape2")
    library = tmp_path / "f.js"
    library.write_text("function f(value) { return false; }")
    function = f"""ex:f a sh:JSFunction ; sh:parameter [ sh:path ex:value ] ;
      sh:returnType xsd:boolean ; sh:jsFunctionName "f" ;
      sh:jsLibrary [ sh:jsLibraryURL "{library.as_uri()}"^^xsd:anyURI ] ."""
    options = {"shacl_graph": VALUE + FUNCTION + function, "inference": "rdfs", "advanced": True}
    with pytest.raises(NotImplementedError, match=JS):
        turbo.validate(_data(kind, LITERAL + SCHEMA), js=True, **options)
    # The function has one parameter, which both languages use.
    sparql = SPARQL_FUNCTION.replace("sh:parameter [ sh:path ex:value ] ;", "")
    both = VALUE + FUNCTION + function + sparql
    options["shacl_graph"] = both
    with pytest.raises(NotImplementedError, match=JS):
        turbo.validate(_data(kind, LITERAL + SCHEMA), js=True, **options)
    _same(
        turbo.validate(_data(kind, LITERAL + SCHEMA), **options),
        _reference(LITERAL + SCHEMA, both),
    )
