"""Deliver a native validation report as pySHACL-shaped result tuples.

pySHACL's ``Validator.run`` passes ``(description, result_node, triples)`` tuples
to ``create_validation_report``. The native engine already rendered every
description (``text`` is their sorted concatenation) and every result graph, so
this module only splits the text into descriptions and pairs each one with its
result node. Objects that pySHACL copies from a source graph are delivered as
``(source_graph, node)`` pairs whose source is the native report graph, which
holds the same copied descriptions the reference would clone.
"""

from collections import defaultdict

from rdflib import BNode, Literal, URIRef
from rdflib.namespace import RDF, SH, NamespaceManager

_COPIED = frozenset(
    {
        SH.sourceConstraintComponent,
        SH.sourceShape,
        SH.focusNode,
        SH.value,
        SH.resultPath,
        SH.sourceConstraint,
    }
)
_FIELDS = (
    ("Source Shape", SH.sourceShape, True),
    ("Focus Node", SH.focusNode, False),
    ("Value Node", SH.value, False),
    ("Result Path", SH.resultPath, True),
    ("Source Constraint", SH.sourceConstraint, True),
)
_RECURSION_LIMIT = 12


class Description:
    """One rendered result description and the fields used to pair it."""

    __slots__ = ("component", "fields", "messages", "text")

    def __init__(self, text):
        self.text = text
        lines = text.splitlines()
        header = lines[0]
        self.component = header[header.rfind("(") + 1 : header.rfind(")")]
        self.fields = {}
        messages = []
        for line in lines[1:]:
            if not line.startswith("\t") or line.startswith("\t\t"):
                continue
            name, _, value = line[1:].partition(": ")
            if name == "Message":
                messages.append(value)
            else:
                self.fields.setdefault(name, value)
        self.messages = tuple(sorted(messages))

    @classmethod
    def split(cls, text):
        """The per-result descriptions of a native report text, in text order."""
        lines = text.splitlines(keepends=True)
        start = 3 if len(lines) > 2 and lines[2].startswith("Results (") else len(lines)
        chunks = []
        for line in lines[start:]:
            if line.startswith("\t") and chunks:
                chunks[-1].append(line)
            else:
                chunks.append([line])
        return [cls("".join(chunk)) for chunk in chunks]

    def bucket(self):
        return self.component, self.messages

    def score(self, candidates):
        return sum(1 for name, options in candidates.items() if self.fields.get(name) in options)


class Renderer:
    """Candidate node renderings, following pySHACL's ``stringify_node``."""

    def __init__(self, report, namespace_sources):
        self.report = report
        self.managers = []
        for source in namespace_sources:
            manager = NamespaceManager(type(report)(), bind_namespaces="none")
            for prefix, namespace in source.namespaces():
                manager.bind(prefix, namespace, override=False, replace=False)
            manager.bind("sh", SH, override=False, replace=False)
            self.managers.append(manager)
        self.cache = {}

    def candidates(self, node):
        if node not in self.cache:
            options = {str(node)}
            for manager in self.managers:
                options.add(self.render(node, manager, 0))
                if isinstance(node, Literal):
                    options.add(self.literal(node, manager, with_value=False))
            self.cache[node] = frozenset(options)
        return self.cache[node]

    def options(self, node):
        """Candidate renderings of node, most likely first, computed lazily."""
        if node is None:
            yield None
            return
        if node in self.cache:
            yield from self.cache[node]
            return
        seen = set()
        for manager in self.managers:
            for option in (
                self.render(node, manager, 0),
                self.literal(node, manager, with_value=False)
                if isinstance(node, Literal)
                else None,
            ):
                if option is not None and option not in seen:
                    seen.add(option)
                    yield option
        if str(node) not in seen:
            yield str(node)

    def render(self, node, manager, depth):
        if isinstance(node, Literal):
            return self.literal(node, manager)
        if isinstance(node, BNode):
            return self.blank(node, manager, depth + 1)
        if isinstance(node, URIRef):
            try:
                return node.n3(namespace_manager=manager)
            except Exception:  # noqa: BLE001 - mirrors the reference rendering fallback
                return str(node)
        return str(node)

    def literal(self, node, manager, *, with_value=True):
        """pySHACL's ``stringify_literal``; the native text omits the converted value."""
        value = None if node.value is None or not with_value else str(node.value)
        lexical = str(node)
        if value is not None and (cut := value.find(" object at 0x")) > 0:
            value = value[:cut]
        text = (
            f'"{lexical}" = {value}' if value is not None and value != lexical else f'"{lexical}"'
        )
        if node.language:
            text += f", lang={node.language}"
        if node.datatype:
            text += f", datatype={self.render(URIRef(node.datatype), manager, 0)}"
        return f"Literal({text})"

    def blank(self, node, manager, depth):
        if depth >= _RECURSION_LIMIT:
            return "<http://recursion.too.deep>"
        graph = self.report
        predicates = list(graph.predicates(node))
        if not predicates:
            return "[ ]"
        if RDF.first in predicates:
            items = (self.render(item, manager, depth + 1) for item in graph.items(node))
            return "( {} )".format(" ".join(items))
        parts = {}
        for predicate in predicates:
            objects = sorted(
                self.render(value, manager, depth + 1) for value in graph.objects(node, predicate)
            )
            if objects:
                parts[predicate.n3(namespace_manager=manager)] = ", ".join(objects)
        return "[ {} ]".format(" ; ".join(f"{p} {o}" for p, o in sorted(parts.items())))


class NativeResults:
    """The reference ``(description, node, triples)`` view of one native report."""

    def __init__(self, report, text, namespace_sources):
        self.report = report
        self.text = text
        self.renderer = Renderer(report, namespace_sources)

    def triples(self, node, into):
        for predicate, value in self.report.predicate_objects(node):
            if predicate in _COPIED:
                into.append((node, predicate, (self.report, value)))
            else:
                into.append((node, predicate, value))
                if predicate == SH.detail:
                    self.triples(value, into)
        return into

    def candidates(self, node):
        return {
            name: self.renderer.candidates(value)
            for name, predicate, _ in _FIELDS
            if (value := self.report.value(node, predicate)) is not None
        }

    def messages(self, node):
        return tuple(
            sorted(
                str(message.value) if isinstance(message, Literal) else str(message)
                for message in self.report.objects(node, SH.resultMessage)
            )
        )

    def key(self, node):
        return str(self.report.value(node, SH.sourceConstraintComponent)), self.messages(node)

    def results(self):
        roots = list(self.report.subjects(RDF.type, SH.ValidationReport))
        nodes = [node for root in roots for node in self.report.objects(root, SH.result)]
        if not nodes:
            return []
        descriptions = Description.split(self.text)
        if len(descriptions) != len(nodes):
            raise RuntimeError(
                f"Native report has {len(nodes)} results but {len(descriptions)} descriptions"
            )
        paired = self.pair(nodes, descriptions)
        return [(paired[node].text, node, self.triples(node, [])) for node in nodes]

    def pair(self, nodes, descriptions):
        buckets = defaultdict(list)
        for description in descriptions:
            buckets[description.bucket()].append(description)
        by_focus = defaultdict(list)
        for bucket, members in buckets.items():
            if len({member.text for member in members}) > 1:
                for member in members:
                    by_focus[(bucket, member.fields.get("Focus Node"))].append(member)
        paired, used = {}, set()
        for node in nodes:
            bucket = buckets.get(self.key(node))
            if not bucket:
                raise RuntimeError(f"Native report result {node} has no description")
            if (bucket[0].bucket(), bucket[0].fields.get("Focus Node")) not in by_focus:
                choice = next(member for member in bucket if id(member) not in used)
            else:
                choice = self.best(node, bucket, by_focus, used)
            used.add(id(choice))
            paired[node] = choice
        return paired

    def best(self, node, bucket, by_focus, used):
        focus_node = self.report.value(node, SH.focusNode)
        pool = []
        for option in self.renderer.options(focus_node):
            pool = [
                member
                for member in by_focus.get((bucket[0].bucket(), option), ())
                if id(member) not in used
            ]
            if pool:
                break
        pool = pool or [member for member in bucket if id(member) not in used]
        if all(member.text == pool[0].text for member in pool):
            return pool[0]
        candidates = self.candidates(node)
        return max(pool, key=lambda member: member.score(candidates))
