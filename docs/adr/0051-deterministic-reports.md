# ADR 0051: Reports do not depend on the process

Status: Accepted

## Context

pySHACL 0.40.2 stores `sh:in` members in a Python set
(`pyshacl/constraints/core/other_constraints.py`) and prints that set in its
default message. Python seeds string hashes per process, so the message, the
report graph that holds it and the order of the text's sorted results change
between runs over the same input. Reports then cannot be diffed, cached or kept
as snapshots without filtering.

## Decision

The same data and shapes, loaded in the same order, give the same report text
and the same canonical report graph in every process. Turbo lists `sh:in`
members in the order of the shape's RDF list. This is a deliberate difference
from pySHACL, recorded in `tests/divergences.toml` under the
`report-determinism` suite.

`tests/test_report_determinism.py` validates one catalogue in fresh processes
with different `PYTHONHASHSEED` values, for native rdflib-turbo graphs, original
RDFLib graphs and Turtle documents. It requires equal text and equal RDFC-1.0
canonical graphs, and runs pySHACL to check that the recorded difference exists.
A new constraint family or message form adds a case there.

## Limits

These are outside the guarantee:

- Blank-node labels. Each report has fresh labels, so that two reports can be
  merged into one graph without joining unrelated nodes. RDFLib's serializers
  print the labels and order by them, so serialized reports differ between runs.
- `sh:message` placeholders bound to a blank node. Turbo prints the node's label
  as pySHACL does, and a parser gives parsed blank nodes fresh labels.
- SPARQL queries whose answer the query leaves open: `LIMIT` without `ORDER BY`,
  the order inside `GROUP_CONCAT`, `RAND()`, `NOW()` and `UUID()`. Native graphs
  return rows in one order, which the test checks. Copies of RDFLib graphs and
  parsed documents do not: the engine's copy is ordered by a hash that is seeded
  per process, and RDFLib's `Memory` store lists all its triples from a Python set.
- Input built in a different order. Several values of one parameter, such as two
  `sh:or` lists, are reported in insertion order, as in pySHACL.
- Python and JavaScript extension code called during validation.

## Consequences

Text and report-graph comparison with pySHACL must allow for `sh:in` member
order. The realistic-validation benchmark marks those cells.
