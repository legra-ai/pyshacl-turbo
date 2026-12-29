"""Require every case in the locally corrected upstream suite to pass, with RDFLib and native graphs."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from divergence_ledger import Ledger, Origin, Suite
from upstream_support.fixture_shapes import FILE_VARIABLE, download


def expected_origin(row):
    """Changed tests, changed input and native substitutes are never upstream passes."""
    if "local_correction" in row:
        return Origin.LOCALLY_CORRECTED
    if "local_web" in row:
        return Origin.LOCALLY_SERVED
    if "native_equivalent" in row:
        return Origin.FIRST_PARTY
    return Origin.VENDORED


def origin_summary(rows):
    result = {}
    for row in rows:
        counts = result.setdefault(row["origin"], Counter())
        counts[row["status"]] += 1
    return {origin: dict(sorted(c.items())) for origin, c in sorted(result.items())}


def reconcile(observed, reference, ledger):
    """Every outcome that differs from the pinned reference run must be in the ledger."""
    if observed["excluded"] == ["SHACL-JS"]:
        reference = without_javascript(reference)
    statuses = {row["id"]: row["status"] for row in reference["cases"]}
    if set(statuses) != {row["id"] for row in observed["cases"]}:
        raise RuntimeError("The upstream reference inventory differs from the Turbo run")
    ledger.reconcile(
        Suite.PYSHACL_UPSTREAM,
        (row["id"] for row in observed["cases"] if row["status"] != statuses[row["id"]]),
    )


def javascript_case(case_id):
    """Upstream SHACL-JS cases, which need pyduktape2 (CPython 3.6 to 3.13 wheels only)."""
    return case_id.startswith(("test/test_js/", "test/issues/test_108.py"))


def without_javascript(report):
    """The report restricted to the cases that run without pyduktape2."""
    cases = [row for row in report["cases"] if not javascript_case(row["id"])]
    return {**report, "excluded": ["SHACL-JS"], "cases": cases}


def check_report(observed, baseline):
    if observed["excluded"] == ["SHACL-JS"] and baseline["excluded"] != observed["excluded"]:
        print(
            "SHACL-JS upstream cases skipped: pyduktape2 is not installed "
            "(it publishes wheels only for CPython 3.6 to 3.13)."
        )
        baseline = without_javascript(baseline)
    for key in ("engine", "reference", "excluded"):
        if observed[key] != baseline[key]:
            raise RuntimeError(f"Changed upstream report contract: {key}")
    if observed["collection_errors"] or observed["exit_status"] != 0:
        raise RuntimeError("The corrected upstream suite did not finish successfully")
    rows = observed["cases"]
    actual_ids = [row["id"] for row in rows]
    expected_ids = {row["id"] for row in baseline["cases"]}
    if len(actual_ids) != len(set(actual_ids)) or set(actual_ids) != expected_ids:
        raise RuntimeError("The upstream case inventory changed or contains duplicates")
    expected = {row["id"]: row for row in baseline["cases"]}
    for row in rows:
        for key in ("native_equivalent", "local_correction", "local_web"):
            if row.get(key) != expected[row["id"]].get(key):
                raise RuntimeError(f"Changed upstream case provenance: {row['id']} ({key})")
        if row.get("origin") != expected_origin(row):
            raise RuntimeError(f"Wrong upstream case origin: {row['id']}")
        if row["status"] != "passed":
            raise RuntimeError(f"Upstream regression: {row['id']} ({row['status']})")
    counts = dict(Counter(row["status"] for row in rows))
    if counts != observed["summary"]:
        raise RuntimeError("Upstream summary disagrees with its case-level results")
    if observed.get("origin_summary") != origin_summary(rows):
        raise RuntimeError("Upstream origin summary disagrees with its case-level results")


def native_graphs_output(output):
    """The report of the run where every turbo alias is on (native rdflib graphs)."""
    return output.with_name(f"{output.stem}-native-graphs{output.suffix}")


def run(output, *options):
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/run_upstream.py"), "--output", str(output), *options],
        check=True,
    )
    return json.loads(output.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        # One download for both runs and the audit.
        shapes = Path(folder) / "shapes.ttl"
        shapes.write_bytes(download())
        os.environ[FILE_VARIABLE] = str(shapes)
        check(args.output)


def check(output):
    baseline = json.loads((ROOT / "docs/upstream-coverage.json").read_text())
    reference = json.loads((ROOT / "docs/upstream-reference.json").read_text())
    # Turbo must pass with RDFLib graphs and with native graphs (every alias on).
    runs = {
        "RDFLib graphs": run(output),
        "native graphs": run(native_graphs_output(output), "--native-graphs"),
    }
    for observed in runs.values():
        check_report(observed, baseline)
        reconcile(observed, reference, Ledger.load())
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/audit_reference_fixture.py"),
            "--output",
            str(output.with_name("reference-fixture-audit.json")),
        ],
        check=True,
    )
    for graphs, observed in runs.items():
        origins = observed["origin_summary"]
        print(
            f"CI gate passed with {graphs}: {origins['vendored']['passed']} vendored upstream "
            f"passes, {origins['locally-corrected']['passed']} locally corrected, "
            f"{origins['locally-served']['passed']} served by the local web server and "
            f"{origins['first-party']['passed']} first-party native equivalents "
            f"({observed['summary']['passed']}/{len(observed['cases'])} corrected-suite passes)."
        )
    print("Documented fixture correction audited with both engines.")


if __name__ == "__main__":
    main()
