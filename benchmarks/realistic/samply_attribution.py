"""Attribute samply profiles of profile_driver.py to engine phases and frames.

Usage: python3 samply_attribution.py PROFILE.json.gz [...]

Each profile needs its ``.json.syms.json`` sidecar (``samply record
--unstable-presymbolicate``). Only main-thread samples whose stack contains
``validate_store`` (the native validation call) are counted. The phase table
assigns each sample to the innermost matching frame; the frame table counts the
share of samples whose stack contains the frame anywhere (inclusive).
"""

import bisect
import collections
import gzip
import json
import re
import sys
from pathlib import Path

PHASES = (
    ("report assembly", ("write_result", "report_terms", "ReportTerms", "Report::try_new")),
    ("SPARQL constraints", ("spareval", "sparql", "Sparql")),
    ("target selection", ("focus_nodes", "targets", "targeting")),
    ("sh:class membership", ("is_instance",)),
    ("value/path lookup", ("Evaluation::values", "ObservedValues", "path::", "walk")),
    ("constraint checks", ("evaluate_constraint", "constraint")),
)
FRAMES = {
    "pattern setup (GeneralizedQuadIter::new)": "GeneralizedQuadIter::new",
    "string hashing (StrHash::new)": "StrHash::new",
    "interner lookups": "Interner::get",
    "term decode": "decode_term",
    "sort by rendered string": "sort_by_key",
    "empty rule-delta probe": "<dataset::Dataset as GraphRead>",
    "report write_result": "write_result",
    "report text Display": "display::Display",
    "SPARQL Timer (xsd DateTime)": "eval::Timer",
    "SPARQL evaluator rebuild": "simple_evaluator",
    "malloc": "libsystem_malloc",
    "clock (mach_absolute_time)": "mach_absolute_time",
}


def strip_generics(name):
    out, depth = [], 0
    for index, char in enumerate(name):
        opens_generic = index > 0 and (name[index - 1].isalnum() or name[index - 1] in "_>")
        if char == "<" and (depth or opens_generic):
            depth += 1
        elif char == ">" and depth:
            depth -= 1
        elif not depth:
            out.append(char)
    return "".join(out)


def short(path):
    parts = [part for part in path.split("::") if part]
    return "::".join(parts[-2:])


def clean(name):
    name = strip_generics(re.sub(r"::h[0-9a-f]{16}$", "", name))
    if match := re.match(r"^<(.+?) as (.+?)>::(.+)$", name):
        return f"<{short(match[1])} as {match[2].split('::')[-1]}>::{match[3]}"
    if match := re.match(r"^<(.+?)>::(.+)$", name):
        return f"{short(match[1])}::{match[2]}"
    return short(name) if "::" in name else name


class Symbols:
    def __init__(self, sidecar):
        strings = sidecar["string_table"]
        self.tables = {}
        for library in sidecar["data"]:
            entries = sorted(
                (entry["rva"], entry["size"], strings[entry["symbol"]])
                for entry in library["symbol_table"]
            )
            self.tables[library["debug_name"]] = ([entry[0] for entry in entries], entries)

    def name(self, library, address):
        starts, entries = self.tables.get(library, ([], []))
        index = bisect.bisect_right(starts, address) - 1
        if index >= 0 and address < entries[index][0] + max(entries[index][1], 1):
            return clean(entries[index][2])
        return f"{library}@{address:x}"


class ThreadFrames:
    """Resolve one profiled thread's frames to cleaned symbol names, memoised."""

    def __init__(self, profile, thread, symbols):
        self.libs = profile["libs"]
        self.frames = thread["frameTable"]
        self.funcs = thread["funcTable"]
        self.resources = thread["resourceTable"]
        self.stacks = thread["stackTable"]
        self.symbols = symbols
        self.names = {}

    def name(self, frame):
        if frame not in self.names:
            resource = self.funcs["resource"][self.frames["func"][frame]]
            library = (
                self.libs[self.resources["lib"][resource]]["debugName"]
                if resource is not None and resource >= 0
                else "?"
            )
            self.names[frame] = self.symbols.name(library, self.frames["address"][frame])
        return self.names[frame]

    def chain(self, stack):
        chain = []
        while stack is not None:
            chain.append(self.name(self.stacks["frame"][stack]))
            stack = self.stacks["prefix"][stack]
        return chain


def samples(path):
    with gzip.open(path) as source:
        profile = json.loads(source.read())
    sidecar = Path(str(path).replace(".json.gz", ".json.syms.json"))
    symbols = Symbols(json.loads(sidecar.read_text()))
    for thread in profile["threads"]:
        if thread["name"] != "python":
            continue
        frames = ThreadFrames(profile, thread, symbols)
        for stack in thread["samples"]["stack"]:
            chain = frames.chain(stack)
            if any("validate_store" in name for name in chain):
                yield chain


def phase(chain):
    for name in chain:
        for label, keys in PHASES:
            if any(key in name for key in keys):
                return label
    return "other"


def main():
    labels = [label for label, _ in PHASES] + ["other"]
    phase_rows, frame_rows = [], []
    for path in sys.argv[1:]:
        chains = list(samples(path))  # bounded: one profile of five calls
        total = len(chains)
        counts = collections.Counter(phase(chain) for chain in chains)
        title = Path(path).name.removesuffix(".json.gz")
        phase_rows.append(
            f"| {title} | {total} | "
            + " | ".join(f"{counts[label] / total * 100:.0f}%" for label in labels)
            + " |"
        )
        frame_rows.append(
            (
                title,
                {
                    label: sum(any(key in name for name in chain) for chain in chains) / total
                    for label, key in FRAMES.items()
                },
            )
        )
    print("| Profile | samples | " + " | ".join(labels) + " |")
    print("|---|---:|" + "---:|" * len(labels))
    print("\n".join(phase_rows))
    print()
    print("| Frame on stack | " + " | ".join(title for title, _ in frame_rows) + " |")
    print("|---|" + "---:|" * len(frame_rows))
    for label in FRAMES:
        print(
            f"| {label} | "
            + " | ".join(f"{shares[label] * 100:.0f}%" for _, shares in frame_rows)
            + " |"
        )


if __name__ == "__main__":
    main()
