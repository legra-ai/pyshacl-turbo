"""Write graphs with rdflib-turbo's corrected serializers.

RDFLib can write a part of a list twice, or a number or boolean as something
else, and a report often has lists in the shapes it describes. rdflib-turbo's own
graphs need none of this.
"""

import copy

from rdflib.graph import Graph


def permitted_format(graph, destination, rdf_format):
    # Many uses only read the report, and loading all writers takes a while.
    from rdflib_turbo._serialization import permitted_format as permitted

    return permitted(graph, destination, rdf_format)


def write_graph(graph, rdf_format, **options):
    """Serialize a graph of any class to text or, with an encoding, to bytes."""
    if getattr(graph, "_turbo_native_graph", False):
        return graph.serialize(format=rdf_format, **options)
    rdf_format, found = permitted_format(graph, None, rdf_format)
    return graph.serialize(format=rdf_format, **found, **options)


class ReportGraph(Graph):
    """An RDFLib graph in every way, except that its text is always read back as the same graph.

    A pickle holds a plain ``rdflib.Graph``, which any process with RDFLib can read.
    """

    def serialize(self, destination=None, format="turtle", base=None, encoding=None, **args):
        format, found = permitted_format(self, destination, format)
        return super().serialize(destination, format, base, encoding, **found, **args)

    def __copy__(self):
        return type(self)(self.store, self.identifier)

    def __deepcopy__(self, memo):
        return type(self)(copy.deepcopy(self.store, memo), copy.deepcopy(self.identifier, memo))
