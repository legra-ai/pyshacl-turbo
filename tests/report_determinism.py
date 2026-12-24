"""Validate a fixed catalogue in one process and print every report as JSON.

``tests/test_report_determinism.py`` starts this file in fresh processes that
differ only in ``PYTHONHASHSEED`` and compares what they print. Usage::

    python tests/report_determinism.py ENGINE INPUT_KIND [CASE ...]
"""

from __future__ import annotations

import enum
import importlib
import json
import sys
import warnings
from dataclasses import dataclass, field

PREFIXES = """@prefix ex: <http://example.org/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DECLARE = """ex:ont a owl:Ontology ;
    sh:declare [ sh:prefix "ex" ; sh:namespace "http://example.org/"^^xsd:anyURI ] .
"""


class Engine(enum.StrEnum):
    """The installed validators a worker can run."""

    TURBO = "pyshacl_turbo"
    PYSHACL = "pyshacl"


class InputKind(enum.StrEnum):
    """How the data and shapes reach ``validate``."""

    NATIVE_GRAPH = "native-graph"
    RDFLIB_GRAPH = "rdflib-graph"
    DOCUMENT = "document"

    @property
    def alias(self) -> str:
        """The ``RDFLIB_TURBO_ALIAS`` value that makes ``rdflib.Graph()`` this kind."""
        return "1" if self is InputKind.NATIVE_GRAPH else "0"

    def load(self, turtle: str) -> object:
        """One validation input: a parsed graph, or the Turtle text itself."""
        if self is InputKind.DOCUMENT:
            return turtle
        from rdflib import Graph

        graph = Graph()
        owner = type(graph).__module__.partition(".")[0]
        expected = "rdflib_turbo" if self is InputKind.NATIVE_GRAPH else "rdflib"
        if owner != expected:
            raise RuntimeError(f"{self} inputs need an {expected} graph, not {owner}")
        return graph.parse(data=turtle, format="turtle")


@dataclass(frozen=True)
class Case:
    """One validation whose report must not depend on the process."""

    name: str
    data: str
    shapes: str
    options: dict[str, object] = field(default_factory=dict)
    kinds: tuple[InputKind, ...] = tuple(InputKind)

    def observe(self, engine: Engine, kind: InputKind) -> dict[str, object]:
        options = dict(self.options)
        if kind is InputKind.DOCUMENT:
            options |= {"data_graph_format": "turtle", "shacl_graph_format": "turtle"}
        conforms, report, text = importlib.import_module(engine.value).validate(
            kind.load(PREFIXES + self.data),
            shacl_graph=kind.load(PREFIXES + self.shapes),
            **options,
        )
        return {"conforms": conforms, "text": text, "graph": canonical(report)}


def canonical(report: object) -> list[str]:
    """Sorted N-Triples with RDFC-1.0 blank-node labels (W3C RDF Dataset Canonicalization)."""
    from pyoxigraph import CanonicalizationAlgorithm, Dataset, RdfFormat, parse, serialize

    dataset = Dataset(parse(report.serialize(format="nt", encoding="utf-8"), RdfFormat.N_TRIPLES))
    dataset.canonicalize(CanonicalizationAlgorithm.RDFC_1_0)
    lines = serialize(dataset, format=RdfFormat.N_QUADS).decode("utf-8")
    return sorted(lines.splitlines())


def people(count: int, body: str) -> str:
    return "".join(body.replace("%", str(i)) + "\n" for i in range(count))


CASES = (
    Case(
        "in",
        'ex:a a ex:Light ; ex:color "pink" .',
        """ex:LightShape a sh:NodeShape ; sh:targetClass ex:Light ;
    sh:property [ sh:path ex:color ; sh:in ( "red" "green" "blue" "white" "black" ) ] .""",
    ),
    Case(
        "core",
        people(
            12,
            'ex:p% a ex:P ; ex:status "s%", "t%" ; ex:name % ; ex:label "a"@en, "b"@en, "c"@fr ;'
            ' ex:knows "x%", ex:q% ; ex:score 1, 7, 30 ; ex:start 9 ; ex:end 3 ; ex:mail "no%" .',
        ),
        """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:property [ sh:path ex:status ; sh:in ( "red" ex:green 3 "blue"@en true ) ; sh:maxCount 1 ] ;
    sh:property [ sh:path ex:name ; sh:minCount 2 ; sh:datatype xsd:string ; sh:minLength 9 ] ;
    sh:property [ sh:path ex:label ; sh:languageIn ( "en" "nl" "de" ) ; sh:uniqueLang true ] ;
    sh:property [ sh:path ex:knows ; sh:class ex:P, ex:Q ; sh:nodeKind sh:IRI ; sh:hasValue ex:z ] ;
    sh:property [ sh:path ex:score ; sh:minInclusive 5 ; sh:maxExclusive 30 ; sh:severity sh:Warning ] ;
    sh:property [ sh:path ex:start ; sh:lessThan ex:end ; sh:equals ex:end ; sh:message "x"@en, "y"@nl ] ;
    sh:property [ sh:path ex:mail ; sh:pattern "@", "^mail" ; sh:maxLength 1 ; sh:disjoint ex:mail ] .""",
    ),
    Case(
        "nested",
        people(
            10,
            "ex:p% a ex:P ; ex:address [ ex:zip % ; ex:country [ ex:code 'x%' ] ],"
            " [ ex:zip 'z' ] ; ex:child ex:c%, ex:d% . ex:c% ex:age 'old' .",
        ),
        """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:property [ sh:path ex:address ; sh:node ex:Address ;
        sh:property [ sh:path ex:country ; sh:minCount 1 ; sh:property [ sh:path ex:code ; sh:in ( "nl" "de" "uk" ) ] ] ] ;
    sh:property [ sh:path ex:child ; sh:qualifiedValueShape [ sh:property [ sh:path ex:age ; sh:minCount 1 ;
        sh:datatype xsd:integer ] ] ; sh:qualifiedMinCount 1 ; sh:qualifiedMaxCount 0 ] .
ex:Address a sh:NodeShape ; sh:property [ sh:path ex:zip ; sh:datatype xsd:string ] ;
    sh:property [ sh:path ex:street ; sh:minCount 1 ] .""",
    ),
    Case(
        "logical",
        people(10, "ex:p% a ex:P ; ex:age 'a%' ; ex:born 'b%' ; ex:kind ex:k% ."),
        """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:or ( [ sh:path ex:age ; sh:datatype xsd:integer ] [ sh:path ex:died ; sh:minCount 1 ] ) ;
    sh:or ( ex:Integer ex:Literal ) ;
    sh:xone ( [ sh:path ex:age ; sh:minCount 1 ] [ sh:path ex:born ; sh:minCount 1 ] ) ;
    sh:and ( ex:Literal [ sh:nodeKind sh:BlankNode ] ) ;
    sh:not [ sh:nodeKind sh:IRI ], [ sh:path ex:age ; sh:minCount 1 ], ex:Iri .
ex:Integer sh:datatype xsd:integer . ex:Literal sh:nodeKind sh:Literal . ex:Iri sh:nodeKind sh:IRI .""",
    ),
    Case(
        "closed",
        people(10, "ex:p% a ex:P ; ex:name 'n' ; ex:extra %, 'e' ; ex:more [ ex:x % ] ; ex:q% 1 ."),
        """ex:S a sh:NodeShape ; sh:targetClass ex:P ; sh:closed true ;
    sh:ignoredProperties ( rdf:type ex:a ex:b ) ; sh:property [ sh:path ex:name ] .""",
    ),
    Case(
        "paths",
        people(
            10,
            "ex:p% a ex:P ; ex:next ex:n%, [ ex:next ex:n%, 'end%' ] ; ex:alt 'a%' ."
            " ex:n% ex:next ex:m% ; ex:alt ex:p% . ex:m% ex:next ex:p% .",
        ),
        """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:property [ sh:path ( ex:next ex:next ) ; sh:nodeKind sh:Literal ] ;
    sh:property [ sh:path [ sh:alternativePath ( ex:next ex:alt ) ] ; sh:class ex:Q ] ;
    sh:property [ sh:path [ sh:inversePath ex:alt ] ; sh:maxCount 0 ] ;
    sh:property [ sh:path [ sh:zeroOrMorePath ex:next ] ; sh:in ( ex:a ex:b ex:c ) ] ;
    sh:property [ sh:path [ sh:oneOrMorePath ex:next ] ; sh:datatype xsd:integer ] ;
    sh:property [ sh:path [ sh:zeroOrOnePath ex:next ] ; sh:nodeKind sh:BlankNode ] ;
    sh:property [ sh:path ( [ sh:inversePath ex:next ] [ sh:zeroOrMorePath ex:alt ] ) ; sh:nodeKind sh:Literal ] .""",
    ),
    Case(
        "sparql",
        people(10, "ex:p% a ex:P ; ex:v %, 'v%', ex:v% ; ex:part [ ex:w % ], [ ex:w 'z' ] ."),
        DECLARE
        + """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:message "{$this} has {?value}", "second" ; sh:prefixes ex:ont ;
        sh:select "SELECT $this ?value WHERE { $this ex:v ?value }" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:prefixes ex:ont ;
        sh:select "SELECT $this ?path ?value WHERE { $this ?path ?value FILTER (?path != ex:v) }" ] ;
    ex:minimum 3 .
ex:Minimum a sh:ConstraintComponent ; sh:parameter [ sh:path ex:minimum ] ;
    sh:nodeValidator [ a sh:SPARQLSelectValidator ; sh:prefixes ex:ont ; sh:message "below {$minimum}: {?value}" ;
        sh:select "SELECT $this ?value WHERE { $this ex:v ?value FILTER (isNumeric(?value) && ?value < $minimum) }" ] .
ex:Even a sh:ConstraintComponent ; sh:parameter [ sh:path ex:even ] ;
    sh:validator [ a sh:SPARQLAskValidator ; sh:prefixes ex:ont ; sh:message "not {$even}", "odd" ;
        sh:ask "ASK { FILTER (isNumeric($value) && $even) }" ] .
ex:T a sh:PropertyShape ; sh:targetClass ex:P ; sh:path ex:v ; ex:even true .""",
    ),
    # SPARQL leaves these answers open: LIMIT without ORDER BY, and GROUP_CONCAT order.
    # Only native graphs keep one row order; see ADR 0051.
    Case(
        "sparql-unordered",
        people(10, "ex:p% a ex:P ; ex:v ex:a%, ex:b%, ex:c%, ex:d%, 'e%' ."),
        DECLARE
        + """ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:message "one: {?value}" ; sh:prefixes ex:ont ;
        sh:select "SELECT $this ?value WHERE { $this ex:v ?value } LIMIT 1" ] ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:message "all: {?value}" ; sh:prefixes ex:ont ;
        sh:select "SELECT $this (GROUP_CONCAT(STR(?v)) AS ?value) WHERE { $this ex:v ?v } GROUP BY $this" ] .""",
        kinds=(InputKind.NATIVE_GRAPH,),
    ),
    Case(
        "blank-nodes",
        people(
            10,
            "[] a ex:P ; ex:id % ; ex:part [ ex:x % ], [ ex:x 'same' ], [ ex:x 'same' ], [] ;"
            " ex:list ( 1 [ ex:y % ] 'z' ) . _:n% a ex:P ; ex:part _:n%, _:shared .",
        )
        + "[] a ex:P . [] a ex:P . [] a ex:P ; ex:part [], [] .",
        """[] a sh:NodeShape ; sh:targetClass ex:P ; sh:nodeKind sh:IRI ;
    sh:property [ sh:path ex:part ; sh:nodeKind sh:IRI ; sh:maxCount 1 ;
        sh:property [ sh:path ex:x ; sh:datatype xsd:integer ; sh:minCount 1 ] ] ;
    sh:property [ sh:path ex:list ; sh:nodeKind sh:Literal ; sh:in ( [ ex:k 1 ] [ ex:k 2 ] "a" "b" ) ] ;
    sh:property [ sh:path ex:part ; sh:hasValue [ ex:k 3 ] ; sh:equals ex:list ; sh:disjoint ex:part ;
        sh:node [ sh:property [ sh:path ex:x ; sh:hasValue 7, "7" ] ] ] ;
    sh:not [ sh:nodeKind sh:BlankNode ], [ sh:class ex:P ] ;
    sh:property [ sh:path ex:id ; sh:in ( 100 101 102 ) ] .""",
    ),
    *(
        Case(
            name,
            people(20, "ex:p% a ex:P ; ex:v 'v%', 'w%', [ ex:x % ] . [] a ex:P ; ex:v 'z%' ."),
            """ex:B a sh:NodeShape ; sh:targetClass ex:P ; sh:property ex:B1, ex:B2 .
ex:B1 sh:path ex:v ; sh:datatype xsd:integer ; sh:in ( 1 2 3 4 5 ) . ex:B2 sh:path ex:w ; sh:minCount 1 .
ex:A a sh:NodeShape ; sh:targetSubjectsOf ex:v ; sh:property [ sh:path ex:v ; sh:maxCount 0 ] .""",
            options,
        )
        for name, options in (
            ("abort-on-first", {"abort_on_first": True}),
            ("meta-shacl", {"meta_shacl": True}),
            (
                "selection",
                {
                    "focus_nodes": [f"http://example.org/p{i}" for i in (7, 3, 11, 5)],
                    "use_shapes": ["http://example.org/B", "http://example.org/A"],
                },
            ),
        )
    ),
    *(
        Case(
            f"inference-{mode}",
            """ex:Student rdfs:subClassOf ex:Person . ex:Person rdfs:subClassOf ex:Agent .
ex:knows rdfs:domain ex:Person ; rdfs:range ex:Agent ; a owl:SymmetricProperty .
ex:teaches owl:inverseOf ex:taughtBy .
"""
            + people(
                8, "ex:s% a ex:Student ; ex:knows ex:k%, [ ex:nick 'n%' ] ; ex:teaches ex:t% ."
            ),
            """ex:S a sh:NodeShape ; sh:targetClass ex:Agent ;
    sh:property [ sh:path ex:name ; sh:minCount 1 ] ;
    sh:property [ sh:path rdf:type ; sh:in ( ex:Person ex:Student ex:Robot ) ] ;
    sh:property [ sh:path ex:knows ; sh:maxCount 0 ; sh:nodeKind sh:Literal ] .
ex:T a sh:NodeShape ; sh:targetObjectsOf ex:teaches ; sh:property [ sh:path ex:taughtBy ; sh:maxCount 0 ] .""",
            {"inference": mode},
        )
        for mode in ("rdfs", "owlrl", "both")
    ),
    Case(
        "advanced",
        people(10, "ex:p% a ex:P ; ex:width % ; ex:height 2 ; ex:part [ ex:width % ] ."),
        DECLARE
        + """ex:Area a sh:NodeShape ; sh:targetClass ex:P ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:tag ; sh:object "small" ] ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:tag ; sh:object "flat" ] ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:tag ; sh:object ex:x ] ;
    sh:rule [ a sh:SPARQLRule ; sh:prefixes ex:ont ;
        sh:construct "CONSTRUCT { $this ex:made [ ex:of ?w ] } WHERE { $this ex:width ?w }" ] .
ex:S a sh:NodeShape ; sh:targetClass ex:P ;
    sh:property [ sh:path ex:tag ; sh:in ( "a" "b" "c" ) ] ;
    sh:property [ sh:path ex:made ; sh:nodeKind sh:Literal ] ;
    sh:expression [ ex:wide ( [ sh:path ex:width ] ) ] .
ex:wide a sh:SPARQLFunction ; sh:parameter [ sh:path ex:op ; sh:datatype xsd:integer ] ; sh:prefixes ex:ont ;
    sh:returnType xsd:boolean ; sh:select "SELECT ?r WHERE { BIND ($op > 20 AS ?r) }" .
ex:Parts a sh:NodeShape ; sh:nodeKind sh:IRI ; sh:property [ sh:path ex:name ; sh:minCount 1 ] ;
    sh:target [ a sh:SPARQLTarget ; sh:prefixes ex:ont ;
        sh:select "SELECT ?this WHERE { ?p a ex:P ; ex:part ?this }" ] .""",
        {"advanced": True},
    ),
)


def main(arguments: list[str]) -> None:
    engine, kind, names = Engine(arguments[0]), InputKind(arguments[1]), arguments[2:]
    warnings.simplefilter("ignore")
    observed = {
        case.name: case.observe(engine, kind)
        for case in CASES
        if kind in case.kinds and (not names or case.name in names)
    }
    json.dump(observed, sys.stdout)


if __name__ == "__main__":
    main(sys.argv[1:])
