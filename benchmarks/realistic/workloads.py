"""Closed set of realistic SHACL validation workloads.

Every workload is a deterministic pair of Turtle documents: a shapes graph and a
data graph of ``nodes`` primary records. ``violating=True`` breaks one record in
ten, cycling through every constraint family of the workload, so the report
exercises each constraint's failure path. ``violating=False`` conforms.

Standard library only: the worker imports this module inside isolated wheel
environments before importing any RDF library.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIXES = """@prefix ex: <urn:example:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
"""


class Workload:
    """A named shapes graph plus its data generator."""

    def __init__(self, name, description, shapes, record, preamble=lambda nodes: ""):
        self.name = name
        self.description = description
        self._shapes = shapes
        self._record = record
        self._preamble = preamble

    def shapes(self):
        return self._shapes() if callable(self._shapes) else self._shapes

    def data(self, nodes, *, violating):
        parts = [PREFIXES, self._preamble(nodes)]
        for index in range(nodes):
            broken = violating and index % 10 == 0
            parts.append(self._record(index, nodes, (index // 10) if broken else None))
        return "".join(parts)


# --- core: value-type, string, range, enumeration, class and nodeKind constraints
CORE_SHAPES = (
    PREFIXES
    + r"""
ex:PersonShape a sh:NodeShape; sh:targetClass ex:Person;
  sh:property [ sh:path ex:name; sh:datatype xsd:string; sh:minLength 1; sh:maxLength 64;
                sh:minCount 1; sh:maxCount 1 ],
              [ sh:path ex:email; sh:nodeKind sh:Literal; sh:maxCount 2;
                sh:pattern "^[^@ ]+@[^@ ]+\\.[a-z]+$" ],
              [ sh:path ex:age; sh:datatype xsd:integer; sh:minInclusive 0;
                sh:maxInclusive 150; sh:maxCount 1 ],
              [ sh:path ex:status; sh:in ( "active" "inactive" "pending" ); sh:minCount 1 ],
              [ sh:path ex:employer; sh:class ex:Organization; sh:nodeKind sh:IRI ],
              [ sh:path ex:homepage; sh:nodeKind sh:IRI ],
              [ sh:path ex:label; sh:uniqueLang true; sh:languageIn ( "en" "nl" "de" ) ] .
ex:OrganizationShape a sh:NodeShape; sh:targetClass ex:Organization;
  sh:property [ sh:path ex:name; sh:datatype xsd:string; sh:minCount 1 ] .
"""
)


def core_preamble(nodes):
    return "".join(
        f'ex:o{index} a ex:Organization; ex:name "Org {index}" .\n'
        for index in range(max(1, nodes // 100))
    )


def core_record(index, nodes, broken):
    kind = None if broken is None else broken % 7
    subject = f"ex:p{index}"
    lines = [f"{subject} a ex:Person"]
    if kind != 0:
        lines.append(f'ex:name "Person {index}"')
    lines.append('ex:email "not-an-email"' if kind == 1 else f'ex:email "p{index}@example.org"')
    lines.append(f"ex:age {200 if kind == 2 else index % 90}")
    lines.append('ex:status "banned"' if kind == 3 else 'ex:status "active"')
    employer = "ex:p0" if kind == 4 else f"ex:o{index % max(1, nodes // 100)}"
    lines.append(f"ex:employer {employer}")
    lines.append(
        f'ex:homepage "http://example.org/{index}"'
        if kind == 5
        else f"ex:homepage <http://example.org/{index}>"
    )
    labels = [f'"P{index}"@en', f'"P{index}"@nl']
    if kind == 6:
        labels.append(f'"Person {index}"@en')
    lines.append("ex:label " + ", ".join(labels))
    return "; ".join(lines) + " .\n"


# --- nested: sh:node into blank-node records and qualified value shapes
NESTED_SHAPES = (
    PREFIXES
    + r"""
ex:AddressShape a sh:NodeShape;
  sh:property [ sh:path ex:street; sh:datatype xsd:string; sh:minCount 1 ],
              [ sh:path ex:postalCode; sh:pattern "^[0-9]{4} ?[A-Z]{2}$"; sh:minCount 1;
                sh:maxCount 1 ],
              [ sh:path ex:country; sh:in ( ex:NL ex:BE ex:DE ); sh:minCount 1 ] .
ex:ContactShape a sh:NodeShape;
  sh:property [ sh:path ex:role; sh:minCount 1; sh:nodeKind sh:IRI ],
              [ sh:path ex:value; sh:datatype xsd:string; sh:minCount 1 ] .
ex:PersonShape a sh:NodeShape; sh:targetClass ex:Person;
  sh:property [ sh:path ex:address; sh:node ex:AddressShape; sh:minCount 1 ],
              [ sh:path ex:contact; sh:node ex:ContactShape;
                sh:qualifiedValueShape [ sh:path ex:role; sh:hasValue ex:Primary ];
                sh:qualifiedMinCount 1; sh:qualifiedMaxCount 1 ] .
"""
)


def nested_record(index, nodes, broken):
    kind = None if broken is None else broken % 5
    postal = "12345" if kind == 0 else f"{1000 + index % 9000} AB"
    country = "ex:FR" if kind == 1 else "ex:NL"
    street = "" if kind == 2 else f'ex:street "Street {index}"; '
    primary = "ex:Secondary" if kind == 3 else "ex:Primary"
    extra = f'[ ex:role ex:Primary; ex:value "+31 {index}" ], ' if kind == 4 else ""
    return (
        f'ex:p{index} a ex:Person; ex:address [ {street}ex:postalCode "{postal}"; '
        f"ex:country {country} ];\n  ex:contact {extra}[ ex:role {primary}; "
        f'ex:value "p{index}@example.org" ], [ ex:role ex:Secondary; ex:value "{index}" ] .\n'
    )


# --- paths: sequence, inverse, alternative and zeroOrMore property paths
PATHS_SHAPES = (
    PREFIXES
    + """
ex:PersonShape a sh:NodeShape; sh:targetClass ex:Person;
  sh:property [ sh:path ( ex:address ex:country ); sh:in ( ex:NL ex:BE ex:DE );
                sh:minCount 1 ],
              [ sh:path [ sh:inversePath ex:member ]; sh:class ex:Team; sh:minCount 1 ],
              [ sh:path [ sh:alternativePath ( ex:email ex:phone ) ]; sh:minCount 1;
                sh:datatype xsd:string ],
              [ sh:path [ sh:zeroOrMorePath ex:reportsTo ]; sh:class ex:Person ] .
"""
)


def paths_preamble(nodes):
    return "ex:Acme a ex:Organization .\n" + "".join(
        f"ex:t{index} a ex:Team .\n" for index in range(max(1, nodes // 50))
    )


def paths_record(index, nodes, broken):
    kind = None if broken is None else broken % 4
    teams = max(1, nodes // 50)
    lines = [
        f"ex:p{index} a ex:Person; ex:address [ ex:country {'ex:FR' if kind == 0 else 'ex:NL'} ]"
    ]
    if kind != 2:
        lines.append(f'ex:email "p{index}@example.org"' if index % 2 else f'ex:phone "+31 {index}"')
    if index:
        lines.append(f"ex:reportsTo {'ex:Acme' if kind == 3 else f'ex:p{(index - 1) // 2}'}")
    text = "; ".join(lines) + " .\n"
    if kind != 1:
        text += f"ex:t{index % teams} ex:member ex:p{index} .\n"
    return text


# --- logical: sh:or, sh:and, sh:not and sh:xone
LOGICAL_SHAPES = (
    PREFIXES
    + """
ex:PersonShape a sh:NodeShape; sh:targetClass ex:Person;
  sh:or ( [ sh:path ex:email; sh:minCount 1 ] [ sh:path ex:phone; sh:minCount 1 ] );
  sh:and ( [ sh:path ex:name; sh:minCount 1; sh:datatype xsd:string ]
           [ sh:path ex:age; sh:datatype xsd:integer; sh:minInclusive 0 ] );
  sh:not [ sh:path ex:status; sh:hasValue "banned" ];
  sh:xone ( [ sh:path ex:ssn; sh:minCount 1 ] [ sh:path ex:passport; sh:minCount 1 ] ) .
"""
)


def logical_record(index, nodes, broken):
    kind = None if broken is None else broken % 4
    lines = [f"ex:p{index} a ex:Person"]
    if kind != 0:
        lines.append(f'ex:email "p{index}@example.org"')
    lines.append(f'ex:name "Person {index}"; ex:age {-1 if kind == 1 else index % 90}')
    lines.append(f'ex:status "{"banned" if kind == 2 else "active"}"')
    lines.append(f'ex:ssn "{index:09d}"')
    if kind == 3:
        lines.append(f'ex:passport "X{index}"')
    return "; ".join(lines) + " .\n"


# --- sparql: SPARQL-based constraints with joins
SPARQL_SHAPES = (
    PREFIXES
    + """
ex:PersonShape a sh:NodeShape; sh:targetClass ex:Person;
  sh:sparql [ sh:message "Minors may not hold a driving licence";
              sh:select \"\"\"SELECT $this ?value WHERE {
                $this <urn:example:age> ?age ; <urn:example:licence> ?value .
                FILTER (?age < 18) }\"\"\" ],
            [ sh:message "Employer must be registered in the person's country";
              sh:select \"\"\"SELECT $this ?value WHERE {
                $this <urn:example:employer> ?value ; <urn:example:country> ?country .
                FILTER NOT EXISTS { ?value <urn:example:country> ?country } }\"\"\" ] .
"""
)


def sparql_preamble(nodes):
    return "".join(
        f"ex:o{index} a ex:Organization; ex:country ex:NL .\n"
        for index in range(max(1, nodes // 100))
    )


def sparql_record(index, nodes, broken):
    kind = None if broken is None else broken % 2
    age = 16 if kind == 0 else 20 + index % 60
    country = "ex:BE" if kind == 1 else "ex:NL"
    return (
        f'ex:p{index} a ex:Person; ex:age {age}; ex:licence "L{index}"; '
        f"ex:employer ex:o{index % max(1, nodes // 100)}; ex:country {country} .\n"
    )


# --- dcat-ap: the published DCAT-AP 3.0.0 SHACL shapes (CC BY 4.0, SEMIC)
DCAT_PREFIXES = """@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix vcard: <http://www.w3.org/2006/vcard/ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""


def dcat_shapes():
    return (HERE / "dcat-ap-3.0.0-SHACL.ttl").read_text()


def dcat_preamble(nodes):
    return DCAT_PREFIXES + (
        'ex:catalog a dcat:Catalog; dct:title "Catalog"@en; dct:description "Data"@en;\n'
        '  dct:publisher ex:agent .\nex:agent a foaf:Agent; foaf:name "Agency" .\n'
        "ex:annual a dct:Frequency .\nex:csv a dct:MediaTypeOrExtent .\n"
    )


def dcat_record(index, nodes, broken):
    kind = None if broken is None else broken % 5
    dataset, distribution = f"ex:d{index}", f"ex:d{index}-csv"
    title = "" if kind == 0 else f'dct:title "Dataset {index}"@en; '
    frequency = "ex:agent" if kind == 1 else "ex:annual"
    access = "" if kind == 2 else f"dcat:accessURL <http://example.org/{index}.csv>; "
    size = '"-1"' if kind == 3 else f'"{1000 + index}"^^xsd:nonNegativeInteger'
    publisher = '"Agency"' if kind == 4 else "ex:agent"
    return (
        f"ex:catalog dcat:dataset {dataset} .\n"
        f'{dataset} a dcat:Dataset; {title}dct:description "About {index}"@en;\n'
        f"  dct:publisher {publisher}; dct:accrualPeriodicity {frequency};\n"
        f'  dcat:keyword "k{index % 20}"@en; dcat:distribution {distribution} .\n'
        f"{distribution} a dcat:Distribution; {access}dct:format ex:csv;\n"
        f"  dcat:byteSize {size} .\n"
        f"<http://example.org/{index}.csv> a rdfs:Resource .\n"
    )


WORKLOADS = {
    workload.name: workload
    for workload in (
        Workload(
            "core",
            "datatype, minLength/maxLength, pattern, range, sh:in, sh:class, sh:nodeKind, "
            "uniqueLang and languageIn on two node shapes",
            CORE_SHAPES,
            core_record,
            core_preamble,
        ),
        Workload(
            "nested",
            "sh:node into blank-node addresses and contacts plus sh:qualifiedValueShape",
            NESTED_SHAPES,
            nested_record,
        ),
        Workload(
            "paths",
            "sequence, inverse, alternative and zeroOrMore property paths",
            PATHS_SHAPES,
            paths_record,
            paths_preamble,
        ),
        Workload(
            "logical",
            "sh:or, sh:and, sh:not and sh:xone",
            LOGICAL_SHAPES,
            logical_record,
        ),
        Workload(
            "sparql",
            "two SPARQL-based constraints (filter and NOT EXISTS join)",
            SPARQL_SHAPES,
            sparql_record,
            sparql_preamble,
        ),
        Workload(
            "dcat-ap",
            "the published DCAT-AP 3.0.0 SHACL shapes (42 node shapes, 300 property "
            "shapes) against generated catalogue records",
            dcat_shapes,
            dcat_record,
            dcat_preamble,
        ),
    )
}
