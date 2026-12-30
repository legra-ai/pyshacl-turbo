"""Every place in a query where a pattern or a function can look at the type of a literal."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo import _algebra
from pyshacl_turbo._literal_facts import Readers
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from random_queries import compare
from rdflib import RDFS, Graph, Literal, URIRef
from rdflib.plugins.sparql import CUSTOM_EVALS
from rdflib.plugins.sparql.algebra import translateQuery
from rdflib.plugins.sparql.operators import (
    _CUSTOM_FUNCTIONS,
    register_custom_function,
    unregister_custom_function,
)
from rdflib.plugins.sparql.parser import parseQuery
from rdflib.plugins.sparql.parserutils import CompValue

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
FUNCTION = """ex:g a sh:SPARQLFunction ; sh:parameter [ sh:path ex:v ] ;
  sh:returnType xsd:boolean ; sh:ask "ASK { $v a ?t }" . """

# In each of these, CONDITION is a place for an expression and PATTERN one for a pattern.
CONDITIONS = {
    "FILTER": "FILTER(CONDITION)",
    "BIND": "BIND(CONDITION AS ?b)",
    "and": "FILTER(isLiteral(?v) && CONDITION)",
    "or": "FILTER(isIRI(?v) || CONDITION)",
    "not": "FILTER(!(CONDITION))",
    "IF": "FILTER(IF(CONDITION, true, false))",
    "IF then": "FILTER(IF(isLiteral(?v), CONDITION, false))",
    "COALESCE": "FILTER(COALESCE(1/0, CONDITION))",
    "comparison": "FILTER((CONDITION) = true)",
    "IN": "FILTER(true IN (false, CONDITION))",
    "text": "FILTER(CONCAT(STR(CONDITION), '') = 'true')",
    "REPLACE": "FILTER(REPLACE(STR(CONDITION), 'true', 'yes', 'i') = 'yes')",
    "SUBSTR": "FILTER(SUBSTR(STR(CONDITION), 1, 4) = 'true')",
    "sum": "FILTER(1 + STRLEN(STR(CONDITION)) * 2 > -1)",
    "in EXISTS": "FILTER EXISTS { ?s <http://e/p> ?v FILTER(CONDITION) }",
    "in NOT EXISTS": "FILTER NOT EXISTS { ?s <http://e/p> ?v FILTER(CONDITION) }",
    "in EXISTS in EXISTS": """FILTER EXISTS { ?s <http://e/p> ?v FILTER NOT EXISTS {
        ?s <http://e/p> ?v FILTER(CONDITION) } }""",
    "in EXISTS in EXISTS in EXISTS": """FILTER EXISTS { ?s <http://e/p> ?v FILTER EXISTS {
        ?s <http://e/p> ?v FILTER EXISTS { ?s <http://e/p> ?v FILTER(CONDITION) } } }""",
    "BIND in EXISTS": "FILTER EXISTS { ?s <http://e/p> ?v BIND(CONDITION AS ?b) FILTER(?b) }",
    "beside OPTIONAL": "OPTIONAL { ?s <http://e/q> ?w } FILTER(CONDITION)",
    "OPTIONAL": "OPTIONAL { ?s <http://e/p> ?v FILTER(CONDITION) }",
    "OPTIONAL in EXISTS": """FILTER EXISTS { ?s <http://e/p> ?v OPTIONAL { ?s <http://e/q> ?w
        FILTER(CONDITION) } FILTER(bound(?w)) }""",
    "MINUS": "MINUS { ?s <http://e/p> ?v FILTER(CONDITION) }",
    "UNION": "{ ?s <http://e/p> ?v FILTER(CONDITION) } UNION { ?s <http://e/q> ?v }",
    "GRAPH": "GRAPH ?g { ?s <http://e/p> ?v FILTER(CONDITION) }",
    "subquery": "{ SELECT ?s { ?s <http://e/p> ?v FILTER(CONDITION) } ORDER BY ?s LIMIT 2 OFFSET 0 }",
    "subquery in EXISTS": "FILTER EXISTS { SELECT ?s { ?s <http://e/p> ?v FILTER(CONDITION) } }",
    "grouped": "{ SELECT ?s (COUNT(*) AS ?n) { ?s <http://e/p> ?v FILTER(CONDITION) } GROUP BY ?s }",
    "beside VALUES": "VALUES ?v { 'x' 1 } FILTER(CONDITION)",
}
# RDFLib cannot run an EXISTS here, but it can call a function.
MODIFIERS = {
    "SELECT expression": "SELECT (CONDITION AS ?b) { BODY }",
    "ORDER BY": "SELECT ?s { BODY } ORDER BY DESC(CONDITION)",
    "GROUP BY": "SELECT ?b { BODY } GROUP BY (CONDITION AS ?b)",
    "HAVING": "SELECT ?v { BODY } GROUP BY ?v HAVING(CONDITION)",
    "aggregate": "SELECT (MAX(CONDITION) AS ?b) (GROUP_CONCAT(?v; SEPARATOR=' ') AS ?c) { BODY }",
}
BODY = "?s <http://e/p> ?v"
LOOKS = {"EXISTS": "EXISTS { ?v a ?t }", "function": "<http://e/g>(?v)"}
HARMLESS = {"EXISTS": "EXISTS { ?v <http://e/q> ?t }", "function": "isLiteral(?v)"}
QUERIES = {name: f"SELECT * {{ {BODY} {text} }}" for name, text in CONDITIONS.items()} | {
    name: text.replace("BODY", BODY) for name, text in MODIFIERS.items()
}


def _sees(query, shapes=FUNCTION):
    readers = Readers(Graph().parse(data=PREFIXES + shapes, format="turtle"), {RDFS.Resource})
    return readers.look(query, {})[0]


@pytest.mark.parametrize("look", LOOKS)
@pytest.mark.parametrize("place", QUERIES)
def test_a_look_at_the_type_of_a_literal_is_seen_everywhere(place, look):
    assert _sees(QUERIES[place].replace("CONDITION", LOOKS[look]))
    # The same query without that look shows that it isn't the place that is refused.
    if not (place in MODIFIERS and look == "EXISTS"):
        assert not _sees(QUERIES[place].replace("CONDITION", HARMLESS[look]))


# RDFLib has a part of its own for the condition of an OPTIONAL that has none.
OPTIONALS = {
    "no condition": ("", False),
    "harmless": ("FILTER(isIRI(?v))", False),
    "harmless EXISTS": ("FILTER EXISTS { ?s <http://e/p> ?v }", False),
    "function": ("FILTER(<http://e/g>(?v))", True),
    "EXISTS": ("FILTER EXISTS { ?v a ?t }", True),
    "EXISTS in EXISTS": ("FILTER EXISTS { ?s <http://e/p> ?v FILTER EXISTS { ?v a ?t } }", True),
    "function in EXISTS": ("FILTER EXISTS { ?s <http://e/p> ?v FILTER(<http://e/g>(?v)) }", True),
}
AROUND = {
    "alone": "OPTIONAL { ?s <http://e/q> ?w CONDITION }",
    "in EXISTS": "FILTER EXISTS { ?s <http://e/p> ?x OPTIONAL { ?s <http://e/q> ?w CONDITION } }",
}


@pytest.mark.parametrize("around", AROUND)
@pytest.mark.parametrize("condition", OPTIONALS)
def test_the_condition_of_an_optional(condition, around, monkeypatch):
    text, sees = OPTIONALS[condition]
    query = f"SELECT * {{ {BODY} {AROUND[around].replace('CONDITION', text)} }}"
    assert _sees(query) == sees

    # This test would notice if the condition were passed over.
    monkeypatch.setitem(_algebra._FIELDS, "LeftJoin", ({"p1", "p2"}, ()))
    monkeypatch.setattr(_algebra, "_NOTES", {*_algebra._NOTES, "expr"})
    assert not _sees(query)


@pytest.mark.parametrize("form", ["ASK { BODY }", "CONSTRUCT { ?s a ?v } { BODY }"])
def test_other_forms_of_queries(form):
    assert not _sees(form.replace("BODY", BODY))
    assert _sees(form.replace("BODY", BODY + " FILTER EXISTS { ?v a ?t }"))


@pytest.mark.parametrize(
    "query",
    [
        "DESCRIBE ?s { ?s <http://e/p> ?v }",
        "SELECT * { SERVICE <http://e/s> { ?s <http://e/p> ?v } }",
        "SELECT * FROM <http://e/g1> { ?s <http://e/p> ?v }",
    ],
)
def test_what_is_not_judged(query):
    assert _sees(query)


def _algebra_of(query="SELECT * { ?s <http://e/p> ?v FILTER EXISTS { ?s <http://e/q> 1 } }"):
    return translateQuery(parseQuery(query)).algebra


def _part(algebra, name):
    return next(part for part, _ in _algebra.parts(algebra) if part.name == name)


def _unknown_part(algebra):
    _part(algebra, "Project")["p"] = CompValue("MadeUp")


def _unknown_item(algebra):
    _part(algebra, "Filter")["made_up"] = "x"


def _unknown_attribute(algebra):
    _part(algebra, "Filter").made_up = "x"


def _part_in_a_plain_field(algebra):
    _part(algebra, "Project")["PV"] = [CompValue("BGP", triples=[])]


def _part_in_a_dictionary(algebra):
    _part(algebra, "BGP")["triples"] = {"x": CompValue("BGP", triples=[])}


def _unknown_value(algebra):
    _part(algebra, "Project")["p"] = object()


def _unknown_value_in_a_plain_field(algebra):
    _part(algebra, "BGP")["triples"] = [(object(),)]


@pytest.mark.parametrize(
    "change",
    [
        _unknown_part,
        _unknown_item,
        _unknown_attribute,
        _part_in_a_plain_field,
        _part_in_a_dictionary,
        _unknown_value,
        _unknown_value_in_a_plain_field,
    ],
)
def test_whatever_is_unknown_in_a_query_is_refused(change, monkeypatch):
    algebra = _algebra_of()
    assert len(list(_algebra.parts(algebra))) > 4
    change(algebra)
    with pytest.raises(_algebra.UnknownPart):
        list(_algebra.parts(algebra))

    class Translated:
        def __init__(self, *_):
            self.algebra = algebra

    monkeypatch.setattr("rdflib.plugins.sparql.algebra.translateQuery", Translated)
    assert _sees("ASK { ?s <http://e/p> ?o }")


@pytest.mark.parametrize("raw", [False, True])
def test_a_function_of_the_program_that_gets_the_data_is_not_judged(raw):
    name = URIRef("http://e/own")
    register_custom_function(name, lambda *_: Literal(True), raw=raw)
    try:
        assert _sees("ASK { ?s <http://e/p> ?o FILTER(<http://e/own>(?o)) }") is raw
    finally:
        unregister_custom_function(name)
    # RDFLib's casts are registered in the same way, and get no data.
    assert not _sees(
        "ASK { ?s <http://e/p> ?o FILTER(<http://www.w3.org/2001/XMLSchema#string>(?o) = 'x') }"
    )


NESTED = {
    "EXISTS in EXISTS": "FILTER EXISTS { ?s <http://e/p> ?v FILTER EXISTS { ?v a ?t } }",
    "NOT EXISTS in NOT EXISTS": """FILTER NOT EXISTS { ?s <http://e/p> ?v
        FILTER NOT EXISTS { ?v a ?t } }""",
    "function in EXISTS": "FILTER EXISTS { ?s <http://e/p> ?v FILTER(<http://e/g>(?v)) }",
}
CALL = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:expression [ ex:f ( sh:this ) ] . "


def _outcome(engine, shapes, function, runner=None):
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    run = (runner or engine.Validator)(
        wrapper.from_rdflib(
            Graph().parse(data=PREFIXES + 'ex:a a ex:C ; ex:p "x" .', format="turtle")
        ),
        shacl_graph=Graph().parse(data=PREFIXES + CALL + FUNCTION + shapes, format="turtle"),
        options={"advanced": True, "inference": "rdfs"},
    )
    run.shacl_graph.add_shacl_function("http://e/f", function, (False,))
    try:
        result = run.run()
    finally:
        # pySHACL leaves them in RDFLib's table if a run stops.
        for name in [name for name in _CUSTOM_FUNCTIONS if str(name).startswith("http://e/")]:
            del _CUSTOM_FUNCTIONS[name]
    return result if runner else result[0]


def _yes(*_):
    return Literal(True)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("name", ["EXISTS in EXISTS", "NOT EXISTS in NOT EXISTS"])
def test_the_query_of_a_function(name):
    def function(data, _):
        return Literal(data.query(f"ASK {{ ?s a <http://e/C> {NESTED[name]} }}").askAnswer)

    assert _outcome(pyshacl, "", function) is True
    with pytest.raises(NotImplementedError, match="literals"):
        _outcome(turbo, "", function)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_the_query_of_a_function_that_calls_a_function():
    def function(data, _):
        text = f"ASK {{ ?s a <http://e/C> {NESTED['function in EXISTS']} }}"
        return Literal(data.query(text).askAnswer)

    assert _outcome(pyshacl, "", function) is True
    with pytest.raises(NotImplementedError, match="literals"):
        _outcome(turbo, "", function)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("name", NESTED)
@pytest.mark.parametrize("kind", ["constraint", "function"])
def test_the_query_of_a_shape(kind, name):
    where = NESTED[name].replace("?s", "$this")
    if kind == "constraint":
        # Without a violation if the class of the literal is there.
        text = where.replace("FILTER NOT", "FILTER", 1) if "NOT" in where else where
        text = text.replace("FILTER EXISTS", "FILTER NOT EXISTS", 1)
        shapes = f"""ex:T a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:select
          \"\"\"SELECT $this {{ $this a <http://e/C> {text} }}\"\"\" ] ."""
    else:
        shapes = f"""ex:T a sh:NodeShape ; sh:targetClass ex:C ; sh:expression [ ex:h ( sh:this ) ] .
          ex:h a sh:SPARQLFunction ; sh:parameter [ sh:path ex:x ] ; sh:returnType xsd:boolean ;
          sh:ask \"\"\"ASK {{ $x a <http://e/C> {where.replace("$this", "$x")} }}\"\"\" ."""
    assert _outcome(pyshacl, shapes, _yes) is (
        name != "NOT EXISTS in NOT EXISTS" or kind != "constraint"
    )
    with pytest.raises(NotImplementedError, match="literals"):
        _outcome(turbo, shapes, _yes)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("name", NESTED)
def test_the_query_of_a_rule(name):
    shapes = f"""ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:SPARQLRule ;
        sh:construct \"\"\"CONSTRUCT {{ $this <http://e/made> 1 }} WHERE {{ $this a <http://e/C>
          {NESTED[name].replace("?s", "$this")} }}\"\"\" ] ;
        sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:called ;
          sh:object [ ex:f ( sh:this ) ] ] ."""
    made = (URIRef("http://e/a"), URIRef("http://e/made"), Literal(1))
    assert made in _outcome(pyshacl, shapes, _yes, ReferenceRunner)
    with pytest.raises(NotImplementedError, match="literals"):
        _outcome(turbo, shapes, _yes, RuleExpandRunner)


def test_an_evaluation_of_the_program_is_not_judged(monkeypatch):
    def function(data, _):
        return Literal(data.query("ASK { ?s <http://e/p> ?o }").askAnswer)

    assert _outcome(turbo, "", function) is True

    def evaluate(context, part):
        raise NotImplementedError

    monkeypatch.setitem(CUSTOM_EVALS, "own", evaluate)
    with pytest.raises(NotImplementedError, match="literals"):
        _outcome(turbo, "", function)


@pytest.mark.parametrize("seed", range(4))
def test_random_queries_that_see_nothing_have_the_same_result(seed):
    found, wrong = compare(seed, 150)
    assert not wrong
    assert found["sees nothing", "same"] > 30
    assert found["sees something", "differs"] > 10
