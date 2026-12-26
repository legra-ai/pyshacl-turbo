"""Realistic SHACL validation benchmarks: pySHACL 0.40.2 against pyshacl-turbo.

Runs the closed workload set in benchmarks/realistic/workloads.py in two isolated
published-wheel uv environments (created by releases.setup) and measures four arms:

- reference: pySHACL with RDFLib graphs (the original libraries);
- dropin: the same unchanged pySHACL user code with every turbo import alias on
  (``import rdflib`` is rdflib-turbo, ``import pyshacl`` is pyshacl_turbo.compat);
- rdflib-graph: ``pyshacl_turbo.validate`` on a real RDFLib Graph (aliases off);
- native: ``pyshacl_turbo.validate`` on an rdflib_turbo Dataset (aliases off).

``--repeated`` adds two arms on the same real RDFLib Graph (aliases off), so the
reuse of an unchanged graph's native copy (rdflib-turbo ADR 0091) is measured
against its first call and against a changed graph:

- rdflib-first: every call is a first call (the kept copy is released untimed);
- rdflib-changed: one triple added and one removed, untimed, before every call.

``rdflib-graph`` then measures the repeated call on an unchanged graph.

Data and shapes are parsed outside the timer; every call passes the shapes graph,
so shape compilation is inside every arm's timer, as in pySHACL user code. One
warmup precedes the retained samples. A speedup is reported only when the
complete report graph (canonical digest) and ``conforms`` equal the reference.
``--profile`` instead writes one cProfile capture per turbo arm and cell.
"""

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import random
import statistics
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WORKLOADS = load("realistic_workloads", ROOT / "benchmarks/realistic/workloads.py").WORKLOADS
ARMS = {
    "reference": ("reference", {}),
    "dropin": ("turbo", {}),
    "rdflib-graph": ("turbo", {"TURBO_ALIAS": "0"}),
    "native": ("turbo", {"TURBO_ALIAS": "0"}),
    "rdflib-first": ("turbo", {"TURBO_ALIAS": "0"}),
    "rdflib-changed": ("turbo", {"TURBO_ALIAS": "0"}),
}
REPEATED_ARMS = ("rdflib-first", "rdflib-changed")
ENVIRONMENTS = {
    "reference": {
        "id": "reference",
        "backend": "reference",
        "requirements": {"rdflib": "==7.6.0", "owlrl": "==7.6.2", "pyshacl": "==0.40.2"},
    },
    "turbo": {
        "id": "turbo",
        "backend": "published",
        "requirements": {
            "rdflib-turbo": "==0.2.21",
            "owlrl-turbo": "==0.2.6",
            "pyshacl-turbo": "==0.10.35",
            "rdflib": "==7.6.0",
        },
    },
}


def turbo_environment(versions):
    """The turbo environment, or the published trio given as provider, facade, owlrl versions."""
    if versions is None:
        return ENVIRONMENTS["turbo"]
    provider, facade, owlrl = versions
    return {
        **ENVIRONMENTS["turbo"],
        "requirements": {
            "rdflib-turbo": f"=={provider}",
            "pyshacl-turbo": f"=={facade}",
            "owlrl-turbo": f"=={owlrl}",
            "rdflib": ENVIRONMENTS["turbo"]["requirements"]["rdflib"],
        },
    }


# ---------------------------------------------------------------- worker side
def untimed_step(arm, data_graph):
    """The untimed step before each call of a repeated-call arm, or None."""
    if arm == "rdflib-first":
        import rdflib_turbo

        return lambda: rdflib_turbo.release_input_copy(data_graph)
    if arm == "rdflib-changed":
        from rdflib import Literal, URIRef

        predicate = URIRef("urn:benchmark:changed")
        counter = iter(range(1 << 62))
        previous = []

        def change():
            # One new row and one removed row: the row set is never the same.
            row = (URIRef("urn:benchmark:subject"), predicate, Literal(next(counter)))
            data_graph.add(row)
            if previous:
                data_graph.remove(previous.pop())
            previous.append(row)

        return change
    return None


def prepare(job):
    """Parse data and shapes outside the timer; return the timed call and its untimed step."""
    workload = WORKLOADS[job["workload"]]
    data = workload.data(job["nodes"], violating=job["violating"])
    shapes_text = workload.shapes()
    arm = job["arm"]
    if arm in {"reference", "dropin"}:
        import pyshacl
        import rdflib

        if bool(getattr(pyshacl, "__turbo__", False)) != (arm == "dropin"):
            raise RuntimeError(f"{arm}: unexpected pyshacl implementation")
        data_graph = rdflib.Graph().parse(data=data, format="turtle")
        shapes = rdflib.Graph().parse(data=shapes_text, format="turtle")
        validate = pyshacl.validate
    elif arm in {"rdflib-graph", *REPEATED_ARMS}:
        import rdflib
        from pyshacl_turbo import validate

        if getattr(rdflib, "__turbo__", False) or "rdflib_turbo" in type(rdflib.Graph()).__module__:
            raise RuntimeError("rdflib-graph arm must use the real RDFLib")
        data_graph = rdflib.Graph().parse(data=data, format="turtle")
        shapes = rdflib.Graph().parse(data=shapes_text, format="turtle")
    elif arm == "native":
        import rdflib_turbo
        from pyshacl_turbo import validate

        data_graph = rdflib_turbo.Dataset().parse(data=data, format="turtle")
        shapes = rdflib_turbo.Dataset().parse(data=shapes_text, format="turtle")
    else:
        raise ValueError(arm)
    return (
        lambda: validate(data_graph, shacl_graph=shapes, inference="none"),
        untimed_step(arm, data_graph),
    )


def graph_digest(triples):
    """Isomorphism-invariant digest by blank-node colour refinement.

    Blank nodes start with one colour and are recoloured from their sorted
    incoming and outgoing edges until the partition is stable. The digest of the
    sorted triples with every blank node replaced by its stable colour is a graph
    invariant: isomorphic report graphs always digest equally. RDFLib's general
    canonicaliser is avoided because it is super-linear on large reports whose
    focus nodes are blank nodes.
    """
    from rdflib import BNode

    triples = list(triples)  # bounded: one validation report
    edges = {}
    for s, p, o in triples:
        if isinstance(s, BNode):
            edges.setdefault(s, []).append(("out", p.n3(), o))
        if isinstance(o, BNode):
            edges.setdefault(o, []).append(("in", p.n3(), s))
    colours = dict.fromkeys(edges, "blank")

    def name(term):
        return colours[term] if isinstance(term, BNode) else term.n3()

    classes = 1
    for _ in range(len(edges) + 1):
        colours = {
            node: hashlib.sha256(
                json.dumps(
                    [colours[node], sorted((d, p, name(other)) for d, p, other in adjacent)]
                ).encode()
            ).hexdigest()
            for node, adjacent in edges.items()
        }
        refined = len(set(colours.values()))
        if refined == classes:
            break
        classes = refined
    lines = sorted(" ".join(name(term) for term in triple) for triple in triples)
    return {
        "triples": len(lines),
        "blank_node_classes": classes,
        "blank_nodes": len(edges),
        "sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest(),
    }


def observe(result):
    from rdflib import RDF, URIRef

    conforms, graph, _text = result
    sh = "http://www.w3.org/ns/shacl#"
    results = sum(1 for _ in graph.triples((None, RDF.type, URIRef(sh + "ValidationResult"))))
    message = URIRef(sh + "resultMessage")
    return {
        "conforms": conforms,
        "results": results,
        "graph": graph_digest(graph),
        # Everything except sh:resultMessage literals, whose wording SHACL does
        # not specify and which in pySHACL's sh:in message follows set order.
        "structure": graph_digest(triple for triple in graph if triple[1] != message),
    }


PHASE_HOOKS = (
    # (module, attribute, phase): wrapped by name at their call sites.
    ("pyshacl_turbo", "_input", "input_conversion"),
    ("pyshacl_turbo", "_prepare_public_shapes", "shape_preparation"),
    ("pyshacl_turbo", "_compile_for_data", "shape_compilation"),
    ("pyshacl_turbo.report_decode", "decode_report", "report_decode"),
)


def install_phase_timers(spent):
    """Wrap turbo's Python phase boundaries; the remainder is engine plus glue."""
    import importlib

    for module_name, attribute, phase in PHASE_HOOKS:
        module = importlib.import_module(module_name)
        original = getattr(module, attribute)

        def timed(*args, _original=original, _phase=phase, **kwargs):
            start = time.perf_counter_ns()
            try:
                return _original(*args, **kwargs)
            finally:
                spent[_phase] = spent.get(_phase, 0) + time.perf_counter_ns() - start

        setattr(module, attribute, timed)


def worker(job):
    load_start = os.getloadavg()
    spent = {}
    phases = []
    if job.get("phases"):
        install_phase_timers(spent)
    run, step = prepare(job)
    samples, cpu = [], []
    first = None
    for index in range(job["repeats"] + 1):
        if step is not None:
            step()
        cpu_start = time.process_time_ns()
        start = time.perf_counter_ns()
        value = run()
        elapsed = time.perf_counter_ns() - start
        cpu_elapsed = time.process_time_ns() - cpu_start
        if index == 0:
            first = observe(value)
        else:
            samples.append(elapsed)
            cpu.append(cpu_elapsed)
            if job.get("phases"):
                phases.append({**spent, "total": elapsed})
        spent.clear()
        del value
    if job.get("profile"):
        import cProfile

        profiler = cProfile.Profile()
        profiler.enable()
        run()
        profiler.disable()
        profiler.dump_stats(job["profile"])
    import resource

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return {
        "load_average_start": load_start,
        "load_average_end": os.getloadavg(),
        "observation": first,
        "samples_ns": samples,
        "samples_cpu_ns": cpu,
        "phases_ns": phases,
        "peak_rss_bytes": peak if sys.platform == "darwin" else peak * 1024,
    }


# ---------------------------------------------------------------- driver side
def run_worker(executable, job, extra_env, timeout):
    env = {**os.environ, **extra_env}
    process = subprocess.run(
        [executable, "-I", "-B", __file__, "--worker", json.dumps(job)],
        check=False,
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
    if process.returncode:
        raise RuntimeError(f"Worker failed for {job}:\n{process.stderr[-4000:]}")
    return json.loads(process.stdout.splitlines()[-1])


def repeats_for(nodes):
    return 5 if nodes <= 1000 else 3


def cpu_spread(value):
    return max(value["samples_cpu_ns"]) / min(value["samples_cpu_ns"])


def measure(executable, job, extra_env, timeout, noisy, passes=3):
    """Pool fresh-process passes until the CPU spread is acceptable; drop no sample."""
    value = run_worker(executable, job, extra_env, timeout)
    value["loads"] = [[value.pop("load_average_start"), value.pop("load_average_end")]]
    while noisy and cpu_spread(value) > noisy and len(value["loads"]) < passes:
        extra = run_worker(executable, job, extra_env, timeout)
        for key in ("conforms", "results", "structure"):
            if extra["observation"][key] != value["observation"][key]:
                raise RuntimeError(f"Report changed between passes for {job}")
        for key in ("samples_ns", "samples_cpu_ns", "phases_ns"):
            value[key] += extra[key]
        value["loads"].append([extra["load_average_start"], extra["load_average_end"]])
        value["peak_rss_bytes"] = max(value["peak_rss_bytes"], extra["peak_rss_bytes"])
    return value


def summarise(value):
    value["median_ms"] = statistics.median(value["samples_ns"]) / 1e6
    value["median_cpu_ms"] = statistics.median(value["samples_cpu_ns"]) / 1e6


PARITY_ORDER = ("full", "messages", "differs")


def agreement(left, right):
    """How two observed reports agree: complete graph, all but messages, or not."""
    if left == right:
        return "full"
    left, right = ({k: v for k, v in one.items() if k != "graph"} for one in (left, right))
    return "messages" if left == right else "differs"


def turbo_agreement(row):
    """Weakest agreement between the reports of a cell's turbo arms; None below two arms."""
    observed = [value["observation"] for arm, value in row["arms"].items() if arm != "reference"]
    if len(observed) < 2:
        return None
    return max((agreement(observed[0], other) for other in observed[1:]), key=PARITY_ORDER.index)


def pool(reports):
    """Merge rounds of one environment pair; every sample and every separate cell is retained."""
    merged = json.loads(json.dumps(reports[0]))
    merged["rounds"] = [
        {key: report[key] for key in ("date", "platform", "source_revision", "harness_sha256")}
        for report in reports
    ]
    rows = {(row["workload"], row["nodes"], row["violating"]): row for row in merged["runs"]}
    for row in merged["runs"]:
        row.setdefault("platform", merged["platform"])
    for report in reports[1:]:
        for key in ("python", "packages"):
            if report[key] != merged[key]:
                raise ValueError(f"Rounds differ in {key}; versions are never mixed in one table")
        for row in report["runs"]:
            cell = (row["workload"], row["nodes"], row["violating"])
            if cell not in rows:
                # Another job's part of the matrix: a cell measured only there.
                rows[cell] = {"platform": report["platform"], **json.loads(json.dumps(row))}
                merged["runs"].append(rows[cell])
                continue
            target = rows[cell]
            if row.get("platform", report["platform"]) != target["platform"]:
                raise ValueError(f"Rounds differ in platform for {cell}; hosts are never mixed")
            if row["arms"].keys() != target["arms"].keys():
                raise ValueError(f"Rounds measured different arms for {cell}")
            for arm, value in row["arms"].items():
                kept = target["arms"][arm]
                for key in ("conforms", "results", "structure"):
                    if value["observation"][key] != kept["observation"][key]:
                        raise ValueError(f"Report changed between rounds for {cell} {arm}")
                for key in ("samples_ns", "samples_cpu_ns", "phases_ns", "loads"):
                    kept[key] += value[key]
                kept["peak_rss_bytes"] = max(kept["peak_rss_bytes"], value["peak_rss_bytes"])
                summarise(kept)
            for arm, parity in row["parity"].items():
                target["parity"][arm] = max(target["parity"][arm], parity, key=PARITY_ORDER.index)
                target["comparisons"][arm] = (
                    target["arms"]["reference"]["median_ms"] / target["arms"][arm]["median_ms"]
                )
    return merged


ARM_TITLES = {
    "dropin": "drop-in",
    "rdflib-graph": "RDFLib Graph",
    "native": "native Dataset",
}
REPEATED_TITLES = {
    "rdflib-first": "RDFLib first call",
    "rdflib-graph": "RDFLib repeated call",
    "rdflib-changed": "RDFLib changed graph",
}


def ratio_cell(row, arm, key):
    value, reference = row["arms"].get(arm), row["arms"].get("reference")
    if value is None:
        return ["—", "—"]
    if reference is None:
        return [f"{value[key]:,.1f}", "—"]
    parity = row["parity"][arm]
    if parity == "differs":
        return [f"{value[key]:,.1f}", "report differs"]
    marker = "" if parity == "full" else " †"
    return [f"{value[key]:,.1f}", f"{reference[key] / value[key]:.1f}×{marker}"]


def render_table(report, key):
    """One Markdown table; key is median_cpu_ms (headline) or median_ms (wall)."""
    header = ["Workload", "Nodes", "Data", "Results", "pySHACL ms"]
    for arm in ("dropin", "rdflib-graph", "native"):
        header += [f"{ARM_TITLES[arm]} ms", "×"]
    lines = ["| " + " | ".join(header) + " |", "|---|---:|---|" + "---:|" * (len(header) - 3)]
    for row in report["runs"]:
        reference = row["arms"].get("reference")
        observed = reference or next(iter(row["arms"].values()), None)
        cells = [
            row["workload"],
            f"{row['nodes']:,}",
            "violating" if row["violating"] else "conforming",
            f"{observed['observation']['results']:,}" if observed else "—",
            f"{reference[key]:,.1f}" if reference else "—",
        ]
        for arm in ("dropin", "rdflib-graph", "native"):
            cells += ratio_cell(row, arm, key)
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def render_repeated(report, key):
    """Repeated-call table: each RDFLib arm against the drop-in (aliases on) time."""
    header = ["Workload", "Nodes", "Data", "drop-in ms"]
    for title in REPEATED_TITLES.values():
        header += [f"{title} ms", "× drop-in"]
    header.append("Reports identical")
    lines = ["| " + " | ".join(header) + " |", "|---|---:|---|" + "---:|" * (len(header) - 3)]
    for row in report["runs"]:
        dropin = row["arms"].get("dropin")
        cells = [
            row["workload"],
            f"{row['nodes']:,}",
            "violating" if row["violating"] else "conforming",
            f"{dropin[key]:,.1f}" if dropin else "—",
        ]
        for arm in REPEATED_TITLES:
            value = row["arms"].get(arm)
            if value is None:
                cells += ["—", "—"]
                continue
            ratio = f"{value[key] / dropin[key]:.2f}" if dropin else "—"
            cells += [f"{value[key]:,.1f}", ratio]
        observations = [
            row["arms"][arm]["observation"]
            for arm in ("reference", "dropin", "native", *REPEATED_TITLES)
            if arm in row["arms"]
        ]
        cells.append("yes" if all(o == observations[0] for o in observations) else "no")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def render_changes(baseline, report):
    """CPU milliseconds and speedup over pySHACL, each as baseline → report."""
    before = {(row["workload"], row["nodes"], row["violating"]): row for row in baseline["runs"]}
    header = ["Workload", "Nodes", "Data"]
    for title in ARM_TITLES.values():
        header += [f"{title} ms", "× pySHACL"]
    lines = ["| " + " | ".join(header) + " |", "|---|---:|---|" + "---:|" * (len(header) - 3)]
    for row in report["runs"]:
        old = before[row["workload"], row["nodes"], row["violating"]]
        cells = [
            row["workload"],
            f"{row['nodes']:,}",
            "violating" if row["violating"] else "conforming",
        ]
        for arm in ARM_TITLES:
            left = ratio_cell(old, arm, "median_cpu_ms")
            right = ratio_cell(row, arm, "median_cpu_ms")
            cells += [f"{a.removesuffix(' †')} → {b}" for a, b in zip(left, right, strict=True)]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def cell_name(row):
    return f"{row['workload']} {row['nodes']:,} {'violating' if row['violating'] else 'conforming'}"


def render_checks(report):
    """What the reports were compared with: pySHACL where it ran, and one another."""
    lines = []
    unchecked = [cell_name(row) for row in report["runs"] if "reference" not in row["arms"]]
    if unchecked:
        lines.append(
            "**No parity check against pySHACL** in this run for: "
            + ", ".join(unchecked)
            + ". pySHACL was not run there, so those cells have no speedup."
        )
    cells = {}
    for row in report["runs"]:
        cells.setdefault(turbo_agreement(row), []).append(cell_name(row))
    titles = {
        "full": "complete report graphs equal",
        "messages": "equal except `sh:resultMessage` wording",
        "differs": "**reports differ**",
        None: "not compared, fewer than two turbo arms",
    }
    lines.append(
        "Turbo arms' reports compared with one another: "
        + "; ".join(f"{titles[key]}: {', '.join(cells[key])}" for key in titles if key in cells)
        + "."
    )
    return "\n\n".join(lines) + "\n"


def write_report(report, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    text = (
        "Median CPU milliseconds per call (headline):\n\n"
        + render_table(report, "median_cpu_ms")
        + "\nMedian wall milliseconds per call:\n\n"
        + render_table(report, "median_ms")
    )
    if any(arm in row["arms"] for row in report["runs"] for arm in REPEATED_ARMS):
        text += "\nRepeated calls, median CPU milliseconds per call:\n\n" + render_repeated(
            report, "median_cpu_ms"
        )
    output.with_suffix(".md").write_text(text + "\n" + render_checks(report))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", help=argparse.SUPPRESS)
    parser.add_argument(
        "--render", type=Path, help="Re-render the Markdown tables of a JSON report"
    )
    parser.add_argument(
        "--pool", type=Path, nargs="+", help="Pool the rounds in these JSON reports into --output"
    )
    parser.add_argument(
        "--compare", type=Path, nargs=2, help="Print a before/after table for two JSON reports"
    )
    parser.add_argument("--environments", type=Path, default=ROOT / "benchmark-artifacts/realistic")
    parser.add_argument("--output", type=Path, default=ROOT / "benchmark-artifacts/realistic.json")
    parser.add_argument("--workloads", nargs="+", choices=list(WORKLOADS), default=list(WORKLOADS))
    parser.add_argument("--nodes", type=int, nargs="+", default=[1000, 10000, 100000])
    parser.add_argument("--arms", nargs="+", choices=list(ARMS))
    parser.add_argument("--timeout", type=float, default=3600)
    parser.add_argument(
        "--noisy",
        type=float,
        help="Pool up to two more passes of an arm whose CPU max/min exceeds this ratio",
    )
    parser.add_argument("--profile", type=Path, help="Directory for one cProfile per cell/arm")
    parser.add_argument("--python", default="3.13")
    parser.add_argument(
        "--repeated",
        action="store_true",
        help="Add the first-call and changed-graph arms of the repeated-call mode",
    )
    parser.add_argument(
        "--turbo-versions",
        nargs=3,
        metavar=("PROVIDER", "FACADE", "OWLRL"),
        help="Published rdflib-turbo, pyshacl-turbo and owlrl-turbo versions of the turbo arm",
    )
    parser.add_argument(
        "--phases", action="store_true", help="Time turbo's Python phase boundaries per call"
    )
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(json.loads(args.worker))))
        return
    if args.render:
        write_report(json.loads(args.render.read_text()), args.render)
        return
    if args.pool:
        write_report(pool([json.loads(path.read_text()) for path in args.pool]), args.output)
        return
    if args.compare:
        print(render_changes(*(json.loads(path.read_text()) for path in args.compare)), end="")
        return
    if args.arms is None:
        args.arms = [arm for arm in ARMS if args.repeated or arm not in REPEATED_ARMS]
    releases = load("releases", ROOT / "benchmarks/releases.py")
    executables, identities = {}, {}
    environments = {**ENVIRONMENTS, "turbo": turbo_environment(args.turbo_versions)}
    for name, env in environments.items():
        project = args.environments / name
        executable = project / ".venv/bin/python"
        if not executable.exists():
            args.environments.mkdir(parents=True, exist_ok=True)
            executable, _ = releases.setup(dict(env), args.environments, None, args.python)
        executables[name] = executable
        identities[name] = json.loads(
            releases.command([executable, "-I", "-B", releases.__file__, "--identity"])
        )
        identities[name]["packages"] = {
            key: value["version"] for key, value in identities[name]["packages"].items()
        }
    report = {
        "date": datetime.now(UTC).isoformat(),
        "platform": platform.platform(),
        "python": identities["turbo"]["python"],
        "packages": {name: value["packages"] for name, value in identities.items()},
        "source_revision": releases.command(["git", "-C", ROOT, "rev-parse", "HEAD"]).strip(),
        "harness_sha256": {
            path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
            for path in ("benchmarks/realistic_validation.py", "benchmarks/realistic/workloads.py")
        },
        "runs": [],
    }
    rng = random.Random(20261218)
    for nodes in args.nodes:
        for workload in args.workloads:
            for violating in (False, True):
                row = {
                    "workload": workload,
                    "nodes": nodes,
                    "violating": violating,
                    "arms": {},
                    "comparisons": {},
                    "parity": {},
                }
                report["runs"].append(row)
                arms = list(args.arms)
                rng.shuffle(arms)
                for arm in arms:
                    if args.profile and arm == "reference":
                        continue
                    env_name, extra = ARMS[arm]
                    job = {
                        "workload": workload,
                        "nodes": nodes,
                        "violating": violating,
                        "arm": arm,
                        "repeats": 1 if args.profile else repeats_for(nodes),
                        "phases": args.phases and arm != "reference",
                    }
                    if args.profile:
                        args.profile.mkdir(parents=True, exist_ok=True)
                        job["profile"] = str(
                            args.profile.resolve()
                            / f"{workload}-{nodes}-{'v' if violating else 'c'}-{arm}.prof"
                        )
                    value = measure(executables[env_name], job, extra, args.timeout, args.noisy)
                    summarise(value)
                    row["arms"][arm] = value
                    print(
                        f"{workload} {nodes} {'violating' if violating else 'conforming'} "
                        f"{arm}: {value['median_ms']:.1f} ms",
                        flush=True,
                    )
                ref = row["arms"].get("reference")
                for arm, value in row["arms"].items():
                    if arm == "reference" or ref is None:
                        continue
                    row["comparisons"][arm] = ref["median_ms"] / value["median_ms"]
                    row["parity"][arm] = agreement(ref["observation"], value["observation"])
                write_report(report, args.output)
    write_report(report, args.output)


if __name__ == "__main__":
    main()
