# Ported from pySHACL 0.40.2, pyshacl/cli.py and pyshacl/cli_rules.py (the module-level
# argument parsers and ShowVersion). Copyright the pySHACL authors; Apache License 2.0,
# see pyshacl_turbo/assets/LICENSE.pyshacl.txt. Each parser is built by a function so
# both command modules can share ShowVersion; the arguments are unchanged.
"""pySHACL's ``pyshacl`` and ``pyshacl_rules`` argument parsers."""

import argparse
import sys

from pyshacl_turbo.compat import __version__


class ShowVersion(argparse.Action):
    def __init__(
        self, option_strings, dest=argparse.SUPPRESS, default=argparse.SUPPRESS, help=None
    ):
        super(ShowVersion, self).__init__(
            option_strings=option_strings, dest=dest, default=default, nargs=0, help=help
        )

    def __call__(self, parser, namespace, values, option_string=None):
        # parser.exit() writes message to stderr before calling sys.exit()
        parser.exit(status=0, message="PySHACL Version: " + str(__version__) + "\n")


def validation_parser():
    parser = argparse.ArgumentParser(
        description="PySHACL {} Validator command line tool.".format(str(__version__))
    )
    parser.add_argument(
        "data",
        metavar="DataGraph",
        help="The file(s) or endpoint containing the Target Data Graph.",
        default=None,
        nargs="*",
    )
    parser.add_argument(
        "-s",
        "--shapes",
        "--shacl",
        dest="shacl",
        action="store",
        nargs="?",
        help="A file containing the SHACL Shapes Graph.",
    )
    parser.add_argument(
        "-e",
        "--ont-graph",
        dest="ont",
        action="store",
        nargs="?",
        help="A file path or URL to a document containing extra ontological information. "
        "RDFS and OWL definitions from this are used to inoculate the DataGraph.",
    )
    parser.add_argument(
        "-i",
        "--inference",
        dest="inference",
        action="store",
        default="none",
        choices=("none", "rdfs", "owlrl", "both"),
        help="Choose a type of inferencing to run against the Data Graph before validating.",
    )
    parser.add_argument(
        "-m",
        "--metashacl",
        dest="metashacl",
        action="store_true",
        default=False,
        help="Validate the SHACL Shapes graph against the shacl-shacl Shapes Graph before validating the Data Graph.",
    )
    parser.add_argument(
        "-q",
        "--sparql-mode",
        dest="sparql_mode",
        action="store_true",
        default=False,
        help="Treat the DataGraph as a SPARQL endpoint, validate the graph at the SPARQL endpoint.",
    )
    parser.add_argument(
        "-im",
        "--imports",
        dest="imports",
        action="store_true",
        default=False,
        help="Allow import of sub-graphs defined in statements with owl:imports.",
    )
    parser.add_argument(
        "-a",
        "--advanced",
        dest="advanced",
        action="store_true",
        default=False,
        help="Enable features from the SHACL Advanced Features specification.",
    )
    parser.add_argument(
        "-j",
        "--js",
        dest="js",
        action="store_true",
        default=False,
        help="Enable features from the SHACL-JS Specification.",
    )
    parser.add_argument(
        "-it",
        "--iterate-rules",
        dest="iterate_rules",
        action="store_true",
        default=False,
        help="Run Shape's SHACL Rules iteratively until the data_graph reaches a steady state.",
    )
    parser.add_argument(
        "--abort",
        dest="abort",
        action="store_true",
        default=False,
        help="Abort on first invalid data.",
    )
    parser.add_argument(
        "--allow-info",
        "--allow-infos",
        dest="allow_infos",
        action="store_true",
        default=False,
        help="Shapes marked with severity of Info will not cause result to be invalid.",
    )
    parser.add_argument(
        "-w",
        "--allow-warning",
        "--allow-warnings",
        dest="allow_warnings",
        action="store_true",
        default=False,
        help="Shapes marked with severity of Warning or Info will not cause result to be invalid.",
    )
    parser.add_argument(
        "--max-depth",
        dest="max_depth",
        action="store",
        nargs="?",
        type=int,
        help='The maximum number of SHACL shapes "deep" that the validator can go before reaching an "endpoint" constraint.',
    )
    parser.add_argument(
        "-d",
        "--debug",
        dest="debug",
        action="store_true",
        default=False,
        help="Output additional verbose runtime messages.",
    )
    parser.add_argument(
        "--validate-each",
        dest="validate_each",
        action="store_true",
        default=False,
        help="Validate each data graph independently when multiple inputs are provided.",
    )
    parser.add_argument(
        "--focus",
        dest="focus",
        action="store",
        help="Optional IRIs of focus nodes from the DataGraph, the shapes will validate only these node. Comma-separated list.",
        nargs="?",
        default=None,
    )
    parser.add_argument(
        "--shape",
        dest="shape",
        action="store",
        help="Optional IRIs of a NodeShape or PropertyShape from the SHACL ShapesGraph, only these shapes will be used to validate the DataGraph. Comma-separated list.",
        nargs="?",
        default=None,
    )
    parser.add_argument(
        "-f",
        "--format",
        dest="format",
        action="store",
        help='Choose an output format. Default is "human".',
        default="human",
        choices=("human", "table", "turtle", "xml", "json-ld", "nt", "n3"),
    )
    parser.add_argument(
        "-df",
        "--data-file-format",
        dest="data_file_format",
        action="store",
        help='Explicitly state the RDF File format of the input DataGraph file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "json-ld", "nt", "n3"),
    )
    parser.add_argument(
        "-sf",
        "--shacl-file-format",
        dest="shacl_file_format",
        action="store",
        help='Explicitly state the RDF File format of the input SHACL file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "json-ld", "nt", "n3"),
    )
    parser.add_argument(
        "-ef",
        "--ont-file-format",
        dest="ont_file_format",
        action="store",
        help='Explicitly state the RDF File format of the extra ontology file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "json-ld", "nt", "n3"),
    )
    parser.add_argument(
        "-V", "--version", action=ShowVersion, help="Show PySHACL version and exit."
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output",
        nargs="?",
        type=argparse.FileType("w"),
        help="Send output to a file (defaults to stdout).",
        default=sys.stdout,
    )
    parser.add_argument(
        "--rules",
        help="Ignore validation options, run PySHACL in Rules Expansion mode. Same as `pyshacl_rules`.",
        action="store_true",
        dest="do_rules",
        default=False,
    )
    parser.add_argument(
        "--server",
        help="Ignore all the rest of the options, start the HTTP Server. Same as `pyshacl_server`.",
        action="store_true",
        dest="server",
        default=False,
    )
    return parser


def rules_parser():
    parser = argparse.ArgumentParser(
        description="PySHACL {} SHACL Rules Expander command line tool.".format(str(__version__))
    )
    parser.add_argument(
        "data",
        metavar="DataGraph",
        help="The file or endpoint containing the Target Data Graph.",
        default=None,
        nargs="?",
    )
    parser.add_argument(
        "-s",
        "--shapes",
        "--shacl",
        dest="shacl",
        action="store",
        nargs="?",
        help="A file containing the SHACL Shapes Graph.",
    )
    parser.add_argument(
        "-e",
        "--ont-graph",
        dest="ont",
        action="store",
        nargs="?",
        help="A file path or URL to a document containing extra ontological information. "
        "RDFS and OWL definitions from this are used to inoculate the DataGraph.",
    )
    parser.add_argument(
        "-i",
        "--inference",
        dest="inference",
        action="store",
        default="none",
        choices=("none", "rdfs", "owlrl", "both"),
        help="Choose a type of inferencing to run against the Data Graph before validating.",
    )
    parser.add_argument(
        "-im",
        "--imports",
        dest="imports",
        action="store_true",
        default=False,
        help="Allow import of sub-graphs defined in statements with owl:imports.",
    )
    parser.add_argument(
        "-j",
        "--js",
        dest="js",
        action="store_true",
        default=False,
        help="Enable features from the SHACL-JS Specification.",
    )
    parser.add_argument(
        "-it",
        "--iterate-rules",
        dest="iterate_rules",
        action="store_true",
        default=False,
        help="Run Shape's SHACL Rules iteratively until the data_graph reaches a steady state.",
    )
    parser.add_argument(
        "-d",
        "--debug",
        dest="debug",
        action="store_true",
        default=False,
        help="Output additional verbose runtime messages.",
    )
    parser.add_argument(
        "--focus",
        dest="focus",
        action="store",
        help="Optional IRIs of focus nodes from the DataGraph, the shapes will validate only these node. Comma-separated list.",
        nargs="?",
        default=None,
    )
    parser.add_argument(
        "--shape",
        dest="shape",
        action="store",
        help="Optional IRIs of a NodeShape or PropertyShape from the SHACL ShapesGraph, only these shapes will be used to validate the DataGraph. Comma-separated list.",
        nargs="?",
        default=None,
    )
    parser.add_argument(
        "-f",
        "--format",
        dest="format",
        action="store",
        help='Choose an output format. Default is "trig" for Datasets and "turtle" for Graphs.',
        default="auto",
        choices=("auto", "turtle", "xml", "trig", "json-ld", "nt", "n3", "nquads"),
    )
    parser.add_argument(
        "-df",
        "--data-file-format",
        dest="data_file_format",
        action="store",
        help='Explicitly state the RDF File format of the input DataGraph file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "trig", "json-ld", "nt", "n3", "nquads"),
    )
    parser.add_argument(
        "-sf",
        "--shacl-file-format",
        dest="shacl_file_format",
        action="store",
        help='Explicitly state the RDF File format of the input SHACL file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "trig", "json-ld", "nt", "n3", "nquads"),
    )
    parser.add_argument(
        "-ef",
        "--ont-file-format",
        dest="ont_file_format",
        action="store",
        help='Explicitly state the RDF File format of the extra ontology file. Default="auto".',
        default="auto",
        choices=("auto", "turtle", "xml", "trig", "json-ld", "nt", "n3", "nquads"),
    )
    parser.add_argument(
        "-V", "--version", action=ShowVersion, help="Show PySHACL version and exit."
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output",
        nargs="?",
        type=argparse.FileType("w"),
        help="Send output to a file (defaults to stdout).",
        default=sys.stdout,
    )
    return parser
