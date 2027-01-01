"""Exercise the serializer plugin and the options returned by rdflib-turbo."""

from pyshacl_turbo._writing import ReportGraph, write_graph
from rdflib import Dataset, URIRef


def test_rules_dataset_and_report_round_trip(tmp_path):
    triple = (URIRef("urn:s"), URIRef("urn:p"), URIRef("urn:o"))
    dataset = Dataset()
    dataset.default_graph.add(triple)
    assert "<urn:s> <urn:p> <urn:o>" in write_graph(dataset, "nt")
    report = ReportGraph()
    report.add(triple)
    path = tmp_path / "report.ttl"
    report.serialize(destination=path)
    assert triple in ReportGraph().parse(path, format="turtle")
