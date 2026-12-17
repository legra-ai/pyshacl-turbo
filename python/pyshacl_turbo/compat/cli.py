"""``pyshacl.cli``: the ``pyshacl`` validation command and its helpers."""

import sys

from pyshacl_turbo.cli import main as _turbo_main
from pyshacl_turbo.cli import report_table
from pyshacl_turbo.compat._cli_parser import ShowVersion, validation_parser

parser = validation_parser()
"""pySHACL's ``pyshacl`` argument parser; ``main`` runs the pyshacl-turbo command."""


def str_is_true(s_var):
    """pySHACL's environment-switch truth: non-empty and not a false spelling."""
    return len(s_var) > 0 and s_var.lower() not in ("0", "f", "n", "false", "no")


def write_validation_output(args, is_conform, v_graph, v_text):
    """Write a validation result to ``args.output`` in ``args.format``, as pySHACL does."""
    if args.format == "human":
        args.output.write(v_text)
        return
    if args.format == "table":
        args.output.write(report_table(is_conform, v_graph))
        return
    if isinstance(v_graph, bytes):
        v_graph = v_graph.decode("utf-8")
    args.output.write(v_graph)


def main(prog=None):
    """Run the command with ``sys.argv`` and exit with pySHACL's status codes."""
    raise SystemExit(_turbo_main(sys.argv[1:]))


__all__ = ["ShowVersion", "main", "parser", "str_is_true", "write_validation_output"]

if __name__ == "__main__":
    main()
