"""Repeat one turbo validation call for a native profiler such as samply.

Usage: python -I profile_driver.py WORKLOAD NODES c|v native|dropin|rdflib LOOPS

Data and shapes are parsed before the loop; one warm-up call precedes LOOPS timed
calls. Set TURBO_ALIAS=0 for the native and rdflib arms.
"""

import importlib.util
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("realistic_workloads", HERE / "workloads.py")
WORKLOADS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WORKLOADS)


def prepare(workload, nodes, violating, arm):
    data = workload.data(nodes, violating=violating)
    shapes = workload.shapes()
    if arm == "native":
        import rdflib_turbo
        from pyshacl_turbo import validate

        factory = rdflib_turbo.Dataset
    elif arm == "dropin":
        import pyshacl
        import rdflib

        if not pyshacl.__turbo__:
            raise RuntimeError("dropin needs the turbo import aliases on")
        validate, factory = pyshacl.validate, rdflib.Graph
    elif arm == "rdflib":
        import rdflib
        from pyshacl_turbo import validate

        factory = rdflib.Graph
    else:
        raise ValueError(arm)
    data_graph = factory().parse(data=data, format="turtle")
    shapes_graph = factory().parse(data=shapes, format="turtle")
    return lambda: validate(data_graph, shacl_graph=shapes_graph, inference="none")


def main():
    name, nodes, mode, arm, loops = sys.argv[1:6]
    run = prepare(WORKLOADS.WORKLOADS[name], int(nodes), mode == "v", arm)
    run()
    samples = []
    for _ in range(int(loops)):
        start = time.perf_counter()
        run()
        samples.append((time.perf_counter() - start) * 1e3)
    print(arm, name, nodes, mode, " ".join(f"{value:.0f}" for value in samples))


if __name__ == "__main__":
    main()
