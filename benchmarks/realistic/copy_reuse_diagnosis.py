"""Why a kept native copy validates slower than a graph parsed natively.

Driver: diag.py --cells core:c nested:c --nodes N --rounds R --output FILE
Each variant runs in a fresh process; the order is shuffled in every round.
"""

import argparse
import gc
import importlib.util
import json
import os
import random
import resource
import statistics
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VARIANTS = {
    # name: (aliases, heap or order under test)
    "dropin": "1",
    "native": "0",
    "native-gcoff": "0",
    "native-ballast": "0",
    "native-ballast-freeze": "0",
    "native-ballast-gcoff": "0",
    "native-docorder": "0",
    "native-setorder": "0",
    "native-rowaddress": "0",
    "native-termaddress": "0",
    "copy": "0",
    "copy-gcoff": "0",
    "copy-freeze": "0",
    "copy-nograph": "0",
    "copy-docorder": "0",
    "copy-setorder": "0",
    "copy-termaddress": "0",
    "copy-docorder-gcoff": "0",
    "copy-hexblank": "0",
    "copy-docorder-hexblank": "0",
}
PHASES = (
    ("_input", "input"),
    ("_prepare_public_shapes", "shapes"),
    ("_compile_for_data", "compile"),
    ("_graph", "report"),
)


def workloads():
    path = next(
        p for p in (HERE / "workloads.py", HERE / "benchmarks/realistic/workloads.py") if p.exists()
    )
    spec = importlib.util.spec_from_file_location("realistic_workloads", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.WORKLOADS


def document_order(graph):
    """The rows in first-seen subject, predicate, object order of Memory's own index."""
    for s, by_predicate in graph.store._Memory__spo.items():
        for p, objects in by_predicate.items():
            for o in objects:
                yield s, p, o


def set_order(graph):
    """The kept copy's order: the store's row set, copied and iterated."""
    return graph.store._Memory__contextTriples[graph.store._Memory__ctx_to_str(graph)].copy()


REORDERED = (
    "copy-docorder",
    "copy-docorder-gcoff",
    "copy-setorder",
    "copy-termaddress",
    "copy-docorder-hexblank",
)
COPIED = {"copy", "copy-hexblank", *REORDERED}


def hex_blank_nodes(graph):
    """The same graph with rdflib-turbo's 32-digit blank-node ids instead of RDFLib's."""
    import rdflib

    names, numbers = {}, random.Random(7)

    def rename(term):
        if type(term) is not rdflib.BNode:
            return term
        if term not in names:
            names[term] = rdflib.BNode(f"{numbers.getrandbits(128) | 1 << 127:032x}")
        return names[term]

    renamed = rdflib.Graph()
    for row in document_order(graph):
        renamed.add(tuple(map(rename, row)))
    assert len(renamed) == len(graph)
    return renamed


class Row(tuple):
    """A context row whose hash, and so its place in the row set, is chosen."""

    __slots__ = ()
    places = None

    def __hash__(self):
        return self.places[id(self)] if self.places else tuple.__hash__(self)


def reorder(graph, order):
    """Replace the store's row set by equal rows that iterate in the chosen order.

    The graph, store and terms stay exact, so the copy is built and reused on
    the ordinary path; only the order in which its rows are read differs.
    """
    rows = [Row(row) for row in document_order(graph)]
    if order == "termaddress":
        rows.sort(key=lambda row: tuple(map(id, row)))
    if order != "setorder":
        Row.places = {id(row): place for place, row in enumerate(rows)}
    contexts = graph.store._Memory__contextTriples
    key = graph.store._Memory__ctx_to_str(graph)
    replaced = set(rows)
    assert len(replaced) == len(contexts[key])
    if order != "setorder":
        assert all(a is b for a, b in zip(replaced.copy(), rows, strict=True))
    contexts[key] = replaced
    return rows


ORDERS = {
    "native-docorder": document_order,
    "native-setorder": set_order,
    "native-rowaddress": lambda graph: sorted(set_order(graph), key=id),
    "native-termaddress": lambda graph: sorted(
        set_order(graph), key=lambda row: tuple(map(id, row))
    ),
}


def worker(variant, name, nodes, violating, repeats):
    workload = workloads()[name]
    data, shapes_text = workload.data(nodes, violating=violating), workload.shapes()
    keep = []
    import rdflib

    if variant == "dropin":
        import pyshacl

        assert pyshacl.__turbo__
        validate = pyshacl.validate
        graph = rdflib.Graph().parse(data=data, format="turtle")
        shapes = rdflib.Graph().parse(data=shapes_text, format="turtle")
    elif variant.startswith("native"):
        import rdflib_turbo
        from pyshacl_turbo import validate

        assert "rdflib_turbo" not in rdflib.Graph.__module__
        shapes = rdflib_turbo.Dataset().parse(data=shapes_text, format="turtle")
        graph = rdflib_turbo.Dataset()
        if variant in ORDERS:
            source = rdflib.Graph().parse(data=data, format="turtle")
            rows = list(ORDERS[variant](source))
            assert len(rows) == len(source)
            default = graph.default_graph
            graph.addN((s, p, o, default) for s, p, o in rows)
            assert len(default) == len(rows)
            del rows, source
        else:
            graph.parse(data=data, format="turtle")
        if "ballast" in variant:
            keep.append(rdflib.Graph().parse(data=data, format="turtle"))
    else:
        from pyshacl_turbo import validate

        graph = rdflib.Graph().parse(data=data, format="turtle")
        shapes = rdflib.Graph().parse(data=shapes_text, format="turtle")
    if variant.endswith("hexblank"):
        graph = hex_blank_nodes(graph)
    if variant in REORDERED:
        keep.append(reorder(graph, variant.split("-")[1]))
    del data
    gc.collect()

    import pyshacl_turbo

    if variant == "copy-nograph":
        # Validate from the finished copy with the Python graph and row set gone.
        original = pyshacl_turbo._input
        retained = []

        def once(source, *args, **kwargs):
            if source is not marker:
                return original(source, *args, **kwargs)
            if not retained:
                retained.append(original(holder.pop(), *args, **kwargs))
            return retained[0]

        holder, marker = [graph], rdflib.Graph()
        pyshacl_turbo._input = once
        full, graph = graph, marker
    call = lambda: validate(graph, shacl_graph=shapes, inference="none")
    conforms, report, _ = call()
    size = len(report)
    del report
    if variant == "copy-nograph":
        import rdflib_turbo

        assert rdflib_turbo.release_input_copy(full)
        del full
        gc.collect()
    if variant.endswith("gcoff"):
        gc.disable()
    if variant.endswith("freeze"):
        gc.collect()
        gc.freeze()

    spent, collections = {}, []
    for attribute, phase in PHASES:
        function = getattr(pyshacl_turbo, attribute)

        def timed(*args, _function=function, _phase=phase, **kwargs):
            start = time.perf_counter_ns()
            try:
                return _function(*args, **kwargs)
            finally:
                spent[_phase] = spent.get(_phase, 0) + (time.perf_counter_ns() - start) / 1e6

        setattr(pyshacl_turbo, attribute, timed)
    started = [0]

    def observe(phase, info):
        if phase == "start":
            started[0] = time.perf_counter_ns()
        else:
            collections.append((info["generation"], (time.perf_counter_ns() - started[0]) / 1e6))

    if variant in COPIED:
        from rdflib_turbo._native import shacl

        copies = shacl._INPUT_COPIES
        assert (copies.built, copies.reused) == (1, 0), (copies.built, copies.reused)
    gc.callbacks.append(observe)
    samples = []
    for _ in range(repeats):
        spent.clear()
        collections.clear()
        faults = resource.getrusage(resource.RUSAGE_SELF).ru_minflt
        start = time.process_time_ns()
        value = call()
        cpu = (time.process_time_ns() - start) / 1e6
        samples.append(
            {
                "cpu": cpu,
                "phases": dict(spent),
                "gc_ms": sum(ms for _, ms in collections),
                "gc_full": sum(1 for g, _ in collections if g == 2),
                "faults": resource.getrusage(resource.RUSAGE_SELF).ru_minflt - faults,
            }
        )
        del value
    return {"conforms": conforms, "report": size, "samples": samples, "load": os.getloadavg()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker")
    parser.add_argument("--cells", nargs="+", default=["core:c", "nested:c", "paths:v"])
    parser.add_argument("--nodes", type=int, default=100000)
    parser.add_argument("--rounds", type=int, default=2)
    parser.add_argument("--repeats", type=int, default=4)
    parser.add_argument("--variants", nargs="+", default=list(VARIANTS), choices=list(VARIANTS))
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(*json.loads(args.worker))))
        return
    rng = random.Random(20261225)
    results = {}
    for cell in args.cells:
        name, mode = cell.split(":")
        found = results[cell] = {variant: [] for variant in args.variants}
        reports = set()
        for _ in range(args.rounds):
            order = list(args.variants)
            rng.shuffle(order)
            for variant in order:
                job = json.dumps([variant, name, args.nodes, mode == "v", args.repeats])
                env = {**os.environ, "TURBO_ALIAS": VARIANTS[variant]}
                done = subprocess.run(
                    [args.python, "-I", "-B", __file__, "--worker", job],
                    env=env,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if done.returncode:
                    raise SystemExit(f"{cell} {variant}:\n{done.stderr[-3000:]}")
                value = json.loads(done.stdout.splitlines()[-1])
                reports.add((value["conforms"], value["report"]))
                found[variant] += value["samples"]
        assert len(reports) == 1, reports
        base = statistics.median(s["cpu"] for s in found[args.variants[0]])
        print(f"\n### {cell} {args.nodes:,}\n")
        print(
            "| variant | CPU ms | min | × | input | shapes | compile | report | gc ms | full gcs | faults |"
        )
        print("|---|" + "---:|" * 10)
        for variant, samples in found.items():
            mid = statistics.median(s["cpu"] for s in samples)
            row = [mid, min(s["cpu"] for s in samples)]
            row = [f"{x:,.0f}" for x in row] + [f"{mid / base:.2f}"]
            for phase in ("input", "shapes", "compile", "report"):
                row.append(f"{statistics.median(s['phases'].get(phase, 0) for s in samples):,.1f}")
            row.append(f"{statistics.mean(s['gc_ms'] for s in samples):,.1f}")
            row.append(f"{statistics.mean(s['gc_full'] for s in samples):.2f}")
            row.append(f"{statistics.median(s['faults'] for s in samples):,.0f}")
            print(f"| {variant} | " + " | ".join(row) + " |", flush=True)
        if args.output:
            args.output.write_text(json.dumps(results, indent=1) + "\n")


if __name__ == "__main__":
    main()
