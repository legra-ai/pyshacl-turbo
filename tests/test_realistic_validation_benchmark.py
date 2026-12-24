"""Realistic validation benchmark: closed workload set and sound report parity."""

import importlib.util
from pathlib import Path

from rdflib import RDF, BNode, Graph, Literal, URIRef

ROOT = Path(__file__).resolve().parents[1]


def harness():
    path = ROOT / "benchmarks" / "realistic_validation.py"
    spec = importlib.util.spec_from_file_location("realistic_validation", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def report(focus_values):
    graph = Graph()
    root = BNode()
    graph.add((root, RDF.type, URIRef("http://www.w3.org/ns/shacl#ValidationReport")))
    for focus, value in focus_values:
        result = BNode()
        graph.add((root, URIRef("http://www.w3.org/ns/shacl#result"), result))
        graph.add((result, URIRef("http://www.w3.org/ns/shacl#focusNode"), focus))
        graph.add((result, URIRef("http://www.w3.org/ns/shacl#value"), Literal(value)))
    return graph


def test_workload_set_is_closed_and_deterministic():
    module = harness()
    assert list(module.WORKLOADS) == ["core", "nested", "paths", "logical", "sparql", "dcat-ap"]
    for workload in module.WORKLOADS.values():
        assert workload.data(20, violating=True) == workload.data(20, violating=True)
        assert workload.data(20, violating=True) != workload.data(20, violating=False)
        Graph().parse(data=workload.data(20, violating=True), format="turtle")
        Graph().parse(data=workload.shapes(), format="turtle")


def test_report_digest_ignores_blank_node_labels_only():
    module = harness()
    focus = [(BNode(), "a"), (BNode(), "a"), (URIRef("urn:x"), "b")]
    relabelled = [(BNode(), value) for _, value in focus[:2]] + focus[2:]
    left, right = report(focus), report(relabelled)
    assert module.graph_digest(left) == module.graph_digest(right)
    changed = report([*focus[:2], (URIRef("urn:x"), "c")])
    assert module.graph_digest(left) != module.graph_digest(changed)


def test_structure_parity_excludes_only_result_messages():
    module = harness()
    graph = report([(URIRef("urn:x"), "a")])
    result = next(graph.objects(None, URIRef("http://www.w3.org/ns/shacl#result")))
    worded = Graph()
    worded += graph
    worded.add((result, URIRef("http://www.w3.org/ns/shacl#resultMessage"), Literal("m")))
    left, right = module.observe((False, graph, "")), module.observe((False, worded, ""))
    assert left["structure"] == right["structure"]
    assert left["graph"] != right["graph"]


def test_repeated_call_arms_are_opt_in_and_change_the_graph():
    module = harness()
    assert set(module.REPEATED_ARMS) <= set(module.ARMS)
    graph = Graph()
    change = module.untimed_step("rdflib-changed", graph)
    change()
    first = set(graph)
    change()
    second = set(graph)
    assert len(first) == len(second) == 1
    assert first != second
    assert module.untimed_step("rdflib-graph", graph) is None


def test_repeated_call_table_compares_with_the_drop_in_time():
    module = harness()
    observation = {"conforms": True, "results": 0}

    def arm(ms):
        return {"median_cpu_ms": ms, "observation": observation}

    report = {
        "runs": [
            {
                "workload": "core",
                "nodes": 1000,
                "violating": False,
                "arms": {
                    "dropin": arm(10.0),
                    "rdflib-first": arm(40.0),
                    "rdflib-graph": arm(12.0),
                    "rdflib-changed": arm(41.0),
                },
            }
        ]
    }
    row = module.render_repeated(report, "median_cpu_ms").splitlines()[-1]
    assert (
        row
        == "| core | 1,000 | conforming | 10.0 | 40.0 | 4.00 | 12.0 | 1.20 | 41.0 | 4.10 | yes |"
    )


def test_turbo_versions_select_the_published_trio_under_test():
    module = harness()
    environment = module.turbo_environment(["0.2.29", "0.10.39", "0.2.6"])
    assert environment["requirements"] == {
        "rdflib-turbo": "==0.2.29",
        "pyshacl-turbo": "==0.10.39",
        "owlrl-turbo": "==0.2.6",
        "rdflib": "==7.6.0",
    }
    assert module.turbo_environment(None) == module.ENVIRONMENTS["turbo"]
