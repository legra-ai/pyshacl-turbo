"""Write graphs with rdflib-turbo's corrected serializers.

RDFLib can write a part of a list twice, or a number or boolean as something
else, and a report often has lists in the shapes it describes. rdflib-turbo's own
graphs need none of this.
"""

import copy

import rdflib_turbo
from rdflib.graph import Graph
from rdflib_turbo._serialization import permitted_format


def write_graph(graph, rdf_format, **options):
    """Serialize a graph of any class to text or, with an encoding, to bytes."""
    return graph.serialize(format=permitted_format(graph, None, rdf_format), **options)


class WrittenGraph(Graph):
    """An RDFLib graph in every way, except that its text is always read back as the same graph.

    A pickle holds a plain ``rdflib.Graph``, which any process with RDFLib can read.
    """

    def serialize(self, destination=None, format="turtle", base=None, encoding=None, **args):
        return super().serialize(
            destination, permitted_format(self, destination, format), base, encoding, **args
        )

    def __copy__(self):
        return type(self)(self.store, self.identifier)

    def __deepcopy__(self, memo):
        return type(self)(copy.deepcopy(self.store, memo), copy.deepcopy(self.identifier, memo))


# With its alias on, RDFLib's class is rdflib-turbo's own.
ReportGraph = Graph if issubclass(Graph, rdflib_turbo.Graph) else WrittenGraph
