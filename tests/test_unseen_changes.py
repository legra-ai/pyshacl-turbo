"""What a function in Python changes and something else misses: as in pySHACL, or a warning."""

import itertools
import logging
import random
import warnings

import pyshacl.graph_abstraction
import pyshacl.rule_expand_runner
import pyshacl.validator
import pyshacl_turbo
import pyshacl_turbo.graph_abstraction
import pyshacl_turbo.rule_expand_runner
import pyshacl_turbo.validator
import pytest
from pyshacl_turbo._changes import Changes
from pyshacl_turbo._extensions import ExtensionHost
from pyshacl_turbo.errors import (
    ChangeByFunctionWarning,
    RemovedStatementWarning,
    UnseenStatementWarning,
)
from pyshacl_turbo_ported.constraints.constraint_component import CustomConstraintComponent
from rdflib import BNode, Dataset, Graph, Literal, Namespace
from rdflib.namespace import RDF, SH

EX = Namespace("http://e/")
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
<http://e/> sh:declare [ sh:prefix "ex" ; sh:namespace "http://e/"^^xsd:anyURI ] .
"""
NEW = EX.a, EX.q, EX.z
OLD = EX.a, EX.p, EX.v
# Without a blank node, so that two graphs can be compared.
FACTS = "@prefix ex: <http://e/> . ex:a ex:p ex:v ."
CALL = "[ ex:f ( sh:this ) ]"
IN_RULE = f"""ex:F a sh:NodeShape ; sh:targetNode ex:a ; sh:order 5 ; sh:rule [ a sh:TripleRule ;
    sh:order 5 ; sh:subject sh:this ; sh:predicate ex:called ; sh:object {CALL} ] . """
IN_CONSTRAINT = f"ex:F a sh:NodeShape ; sh:targetNode ex:a ; sh:order 5 ; sh:expression {CALL} . "
CALLERS = {
    "rule": IN_RULE,
    "constraint": IN_CONSTRAINT,
}
CHANGES = {
    "adds": lambda data: data.add(NEW),
    "removes": lambda data: data.remove(OLD),
    "adds what is there": lambda data: data.add(OLD),
    "adds and removes": lambda data: (data.add(NEW), data.remove(NEW)),
    "removes and adds": lambda data: (data.remove(OLD), data.add(OLD)),
    "nothing": lambda data: None,
}


def _constraint(body, order=9):
    return f"ex:C a sh:NodeShape ; sh:targetNode ex:a ; sh:order {order} ; {body} ."


def _rule(body, order=9):
    return (
        f"ex:R a sh:NodeShape ; sh:targetNode ex:a ; sh:order {order} ; sh:rule [ {body} ; "
        f"sh:order {order} ] ."
    )


def _query(text):
    return f'sh:prefixes <http://e/> ; sh:select "{text}"'


# For `ex:q`, which "adds" changes, and `ex:p`, which "removes" changes.
CONSTRAINTS = {
    "count": "sh:property [ sh:path ex:q ; sh:maxCount 0 ] , [ sh:path ex:p ; sh:minCount 1 ]",
    "closed": "sh:closed true ; sh:ignoredProperties ( ex:p ex:called )",
    "SPARQL": f"sh:sparql [ {_query('SELECT $this { $this ex:q ex:z }')} ]",
    "nested": "sh:not [ sh:property [ sh:path [ sh:inversePath ex:r ] ; sh:maxCount 0 ] ] , "
    "[ sh:property [ sh:path ( ex:q ex:r ) ; sh:maxCount 0 ] ]",
    "other shape": "sh:node ex:Other . ex:Other sh:property [ sh:path ex:q ; sh:maxCount 0 ]",
}
RULES = {
    "path": "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; "
    "sh:object [ sh:path ex:q ]",
    "condition": "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object 1 ; "
    "sh:condition [ sh:property [ sh:path ex:q ; sh:minCount 1 ] ]",
    "query": "a sh:SPARQLRule ; sh:prefixes <http://e/> ; "
    'sh:construct "CONSTRUCT { $this ex:made ?o } WHERE { $this ex:q ?o }"',
}
TARGETS = {
    "subjects": "ex:C a sh:NodeShape ; sh:order 9 ; sh:targetSubjectsOf ex:q ; "
    "sh:nodeKind sh:Literal .",
    "query": "ex:C a sh:NodeShape ; sh:order 9 ; sh:nodeKind sh:Literal ; "
    f"sh:target [ a sh:SPARQLTarget ; {_query('SELECT ?this { ?this ex:q ex:z }')} ] .",
}
READERS = {
    **{f"constraint {name}": _constraint(body) for name, body in CONSTRAINTS.items()},
    **{f"rule {name}": _rule(body) for name, body in RULES.items()},
    **{f"target {name}": text for name, text in TARGETS.items()},
    "nothing": "",
}


def _shapes(text):
    return Graph().parse(data=PREFIXES + text, format="turtle")


def _run(engine, call, shapes, change, *, facts=FACTS, extend=None, name="f", **options):
    """The answer, the caller's data and the warnings of Turbo about changes."""
    data = Graph().parse(data=facts, format="turtle")
    runner = engine.validator.Validator
    if call == "rules":
        runner = engine.rule_expand_runner.RuleExpandRunner
    run = runner(
        engine.graph_abstraction.DataGraph.from_rdflib(data),
        shacl_graph=_shapes(shapes),
        options={"advanced": True, "logger": logging.getLogger(__name__), **options},
    )

    def function(graph, node):
        change(graph)
        return Literal(True)

    run.shacl_graph.add_shacl_function(EX[name], function, (False,))
    if extend is not None:
        extend(run.shacl_graph)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        found = run.run()
    told = [w.message for w in caught if isinstance(w.message, ChangeByFunctionWarning)]
    if call == "rules":
        answer = set(getattr(found, "impl", found))
    else:
        report = found[1]
        answer = (
            found[0],
            sorted(
                tuple(report.value(r, p) for p in (SH.focusNode, SH.sourceConstraintComponent))
                for r in report.subjects(RDF.type, SH.ValidationResult)
            ),
        )
    return answer, set(data), told


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
@pytest.mark.parametrize("change", CHANGES)
@pytest.mark.parametrize("reader", READERS)
@pytest.mark.parametrize("caller", CALLERS)
def test_the_answer_is_that_of_pyshacl_or_there_is_a_warning(caller, reader, change, call, inplace):
    shapes = CALLERS[caller] + READERS[reader]
    *expected, _ = _run(pyshacl, call, shapes, CHANGES[change], inplace=inplace)
    *found, told = _run(pyshacl_turbo, call, shapes, CHANGES[change], inplace=inplace)
    # pySHACL runs the constraints of shapes in an arbitrary order.
    assert found == expected or told
    if caller != "constraint" and change == "adds":
        assert found == expected
        assert not told
    if change in ("nothing", "adds what is there", "adds and removes"):
        assert not told
    if reader == "nothing":
        assert not any(isinstance(each, UnseenStatementWarning) for each in told)


COUNT = _constraint(CONSTRAINTS["count"])
BEFORE = _rule(RULES["path"].replace("ex:q", "ex:p"), order=1)
AFTER = _rule(RULES["path"].replace("ex:q", "ex:p"))


def _told(shapes, change, call=pyshacl_turbo.validate, name="f", **options):
    """How many statements each warning of a public function is about."""
    given = pyshacl_turbo.ShapesGraph(_shapes(shapes))

    def function(data, node):
        change(data)
        return Literal(True)

    given.add_shacl_function(EX[name], function, (False,))
    data = Graph().parse(data=FACTS, format="turtle")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        call(data, shacl_graph=given, **{"advanced": True, **options})
    return [w.message.count for w in caught if isinstance(w.message, ChangeByFunctionWarning)]


@pytest.mark.parametrize("inplace", [False, True])
def test_the_warning_says_how_many(inplace):
    def change(data):
        for number in range(3):
            data.add((EX.a, EX.q, Literal(number)))
        data.add((EX.a, EX.unread, EX.z))

    shapes = IN_CONSTRAINT + COUNT
    answer, data, (told,) = _run(pyshacl_turbo, "validate", shapes, change, inplace=inplace)
    assert answer == (True, [])
    assert type(told) is UnseenStatementWarning
    assert told.count == 3
    assert "ran: 3. " in str(told)
    assert ((EX.a, EX.unread, EX.z) in data) is inplace


NOT_READ = {
    "the rule runs before": BEFORE,
    "each shape repeats its own rules": BEFORE,
    "nothing asks for this predicate": _constraint("sh:nodeKind sh:IRI"),
    "it only makes such statements": _rule(
        "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:p ; sh:object ex:v", order=1
    ),
    "the shape is deactivated": _constraint("sh:deactivated true ; sh:closed true"),
    "the rule is deactivated": _rule(RULES["query"] + "; sh:deactivated true"),
    "the shape is open": _constraint("sh:closed false"),
    "a target without constraints": "ex:C a sh:NodeShape ; sh:targetSubjectsOf ex:p .",
    "only described": _constraint('sh:nodeKind sh:IRI ; sh:name "ex:p"'),
}


@pytest.mark.parametrize("name", NOT_READ)
def test_no_warning_if_nothing_misses_the_change(name):
    shapes = IN_RULE + NOT_READ[name]
    assert not _told(shapes, CHANGES["removes"], iterate_rules="repeats" in name)
    assert _told(shapes + AFTER.replace("ex:R", "ex:R2"), CHANGES["removes"]) == [1]


def test_rules_alone_do_not_warn_about_constraints():
    # Text has no data of the caller in which the statement could stay.
    shapes = IN_RULE + _constraint("sh:closed true")
    assert _told(shapes, CHANGES["removes"]) == [1]
    run = pyshacl_turbo._later_readers.Readers(
        _shapes(shapes), [], rules=True, validates=False, repeats=False
    ).after({EX.f})
    assert not run.read(EX.p)


def test_only_the_shapes_that_run_count():
    shapes = IN_CONSTRAINT + _constraint("sh:closed true")
    selected = [str(EX.F)]
    assert not _told(shapes, CHANGES["adds"], use_shapes=selected)
    assert _told(shapes, CHANGES["adds"], use_shapes=[*selected, str(EX.C)]) == [1]


def test_rules_of_the_same_shape_are_repeated():
    body = RULES["path"].replace("ex:q", "ex:p") + " ; sh:order 1"
    shapes = IN_RULE.removesuffix(". ") + f"; sh:rule [ {body} ] . "
    assert not _told(shapes, CHANGES["removes"])
    assert _told(shapes, CHANGES["removes"], iterate_rules=True) == [1]


def _in_order(text, shape, rule):
    """These shapes in Turtle with these values of sh:order; None is none."""
    for name, value in (("SHAPE", shape), ("RULE", rule)):
        text = text.replace(name, "" if value is None else f"; sh:order {value} ")
    return text


def _unordered(name, body):
    return (
        f"ex:{name} a sh:NodeShape ; sh:targetNode ex:a SHAPE ; sh:rule [ a sh:TripleRule ; "
        f"sh:subject sh:this ; {body} RULE ] . "
    )


def _once(predicate):
    """Only for nodes with this one, which an earlier rule makes."""
    return f"; sh:condition [ sh:property [ sh:path ex:{predicate} ; sh:minCount 1 ] ]"


REMOVES = _unordered("A", f"sh:predicate ex:called ; sh:object {CALL}")
# With these conditions pySHACL gives the same answer in each order that the shapes can have.
COPIES = _unordered("B", f"sh:predicate ex:copy ; sh:object [ sh:path ex:p ] {_once('called')}")
MAKES_AGAIN = _unordered(
    "B",
    f"sh:predicate ex:p ; sh:object ex:v {_once('called')} RULE ] , [ a sh:TripleRule ; "
    f"sh:subject sh:this ; sh:predicate ex:again ; sh:object 1 {_once('called')}",
)
LOOKS = _unordered(
    "D", f"sh:predicate ex:there ; sh:object [ ex:there ( sh:this ) ] {_once('again')}"
)
LOOKED = {
    "copy": _constraint("sh:property [ sh:path ex:copy ; sh:minCount 1 ]"),
    "there": _constraint("sh:property [ sh:path ex:there ; sh:hasValue false ]"),
}
# The orders of each rule in its own shape. The shapes have the same one, or none.
ORDERS = {
    "lower later": (5, 1, 1),
    "higher later": (5, 6, 7),
    "the same": (1, 1, 1),
    "none": (None, None, None),
    "negative": (0, -1, -2),
}


def _looks(graph):
    graph.add_shacl_function(EX.there, lambda data, node: Literal(OLD in data), (False,))


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("orders", ORDERS)
@pytest.mark.parametrize("rules", [(REMOVES, COPIES), (REMOVES, MAKES_AGAIN, LOOKS)])
def test_pyshacl_finds_a_violation_in_each_order_of_the_shapes(rules, orders):
    looked = LOOKED["copy" if len(rules) == 2 else "there"]
    ordered = [_in_order(rule, None, order) for rule, order in zip(rules, ORDERS[orders])]
    for each in itertools.permutations(ordered):
        shapes = "".join(each) + looked
        (conforms, _), *_ = _run(pyshacl, "validate", shapes, CHANGES["removes"], extend=_looks)
        assert conforms is False


@pytest.mark.parametrize("iterate", [False, True])
@pytest.mark.parametrize("shape", [None, 3])
@pytest.mark.parametrize("orders", ORDERS)
def test_the_order_of_a_rule_counts_only_in_its_shape(orders, shape, iterate):
    first, second, third = ORDERS[orders]

    def told(looked, *rules):
        text = "".join(_in_order(rule, shape, order) for rule, order in rules)
        given = pyshacl_turbo.ShapesGraph(_shapes(text + LOOKED[looked]))

        def removes(data, node):
            data.remove(OLD)
            return Literal(True)

        given.add_shacl_function(EX.f, removes, (False,))
        _looks(given)
        data = Graph().parse(data=FACTS, format="turtle")
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            pyshacl_turbo.validate(data, shacl_graph=given, advanced=True, iterate_rules=iterate)
        return [type(w.message) for w in caught]

    assert told("copy", (REMOVES, first), (COPIES, second)) == [UnseenStatementWarning]
    assert told("there", (REMOVES, first), (MAKES_AGAIN, second), (LOOKS, third)) == [
        RemovedStatementWarning
    ]


@pytest.mark.parametrize("iterate", [False, True])
def test_the_order_of_the_shapes_comes_first(iterate):
    # The rule of the earlier shape has the higher order of its own.
    shapes = _in_order(REMOVES, 5, 1) + _in_order(COPIES, 4, 9)
    assert not _told(shapes, CHANGES["removes"], iterate_rules=iterate)
    shapes = _in_order(REMOVES, 5, 9) + _in_order(COPIES, 6, 1)
    assert _told(shapes, CHANGES["removes"], iterate_rules=iterate) == [1]


COMPONENT = """ex:Check a sh:ConstraintComponent ; sh:parameter [ sh:path ex:check ] .
    ex:K a sh:NodeShape ; sh:targetNode ex:a ; ex:check 1 . """
LOOKS_AT_ONCE = LOOKS.replace(_once("again"), "")
IF_K = _unordered("D", "sh:predicate ex:there ; sh:object 1 ; sh:condition ex:K")
BEFORE_THE_COMPONENT = {
    "nothing": "",
    "a rule with another function": _in_order(LOOKS_AT_ONCE, 2, None),
    "a rule with the same shape as its condition": _in_order(IF_K, 2, None),
}


@pytest.mark.parametrize("name", BEFORE_THE_COMPONENT)
def test_a_component_can_miss_that_a_rule_made_a_statement_again(name):
    class Looking(_Changing):
        def evaluate(self, executor, data, focus_value_nodes, path):
            seen.append(OLD in data)
            return True, []

    def extend(graph):
        (declared,) = graph.custom_constraints
        graph._custom_constraints = [Looking(graph, declared.node, declared.parameters, [], [], [])]
        _looks(graph)

    seen = []
    shapes = _in_order(REMOVES, 1, None) + BEFORE_THE_COMPONENT[name]
    shapes += _in_order(MAKES_AGAIN, 3, None) + COMPONENT
    given = pyshacl_turbo.ShapesGraph(_shapes(shapes))
    extend(given)
    given.add_shacl_function(EX.f, lambda data, node: data.remove(OLD) or Literal(True), (False,))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        pyshacl_turbo.validate(
            Graph().parse(data=FACTS, format="turtle"), shacl_graph=given, advanced=True
        )
    # Once more for the condition.
    assert seen == [False] * (1 + ("condition" in name))
    assert [type(w.message) for w in caught] == [RemovedStatementWarning]


@pytest.mark.parametrize("repeats", [False, True])
@pytest.mark.parametrize("seed", range(150))
def test_what_runs_after_or_between_is_found_as_by_trying_all_pairs(seed, repeats):
    pick = random.Random(seed)
    rules, text = [], ""
    for number in range(pick.randint(1, 6)):
        shape, calls = pick.choice("ABC"), pick.choice(["f", "g", None])
        rules.append((shape, pick.randint(0, 2), calls))
        value = f"[ ex:{calls} ( sh:this ) ]" if calls else f"[ sh:path ex:r{number} ]"
        text += (
            f"ex:{shape} sh:rule [ a sh:TripleRule ; sh:order {rules[-1][1]} ; sh:subject sh:this ; "
            f"sh:predicate ex:m{number} ; sh:object {value} ] . "
        )
    shapes = {shape: pick.randint(0, 1) for shape in "ABC"}
    for shape, order in shapes.items():
        text += f"ex:{shape} a sh:NodeShape ; sh:targetNode ex:a ; sh:order {order} . "

    def after(later, earlier):
        (shape, order, _), (other, before, _) = rules[later], rules[earlier]
        if shape != other:
            return shapes[shape] >= shapes[other]
        return repeats or (later != earlier and order >= before)

    numbers = range(len(rules))
    first = [n for n in numbers if rules[n][2] == "f"]
    last = [n for n in numbers if rules[n][2] == "g"]
    # What a rule makes comes after the function that it calls. If no rule calls the other one,
    # something else does, and that comes after all rules.
    later = {n for n in numbers if any(n == f or after(n, f) for f in first)}
    between = {n for n in later if not last or any(after(g, n) for g in last)}
    readers = pyshacl_turbo._later_readers.Readers(
        _shapes(text), [], rules=True, validates=False, repeats=repeats
    )
    predicates = {n: EX[f"m{n}"] for n in numbers}
    made = readers.made_between({EX.f}, {EX.g}, set(predicates.values()))
    assert made == {predicates[n] for n in between}
    run = readers.after({EX.f})
    for n in numbers:
        if rules[n][2] is None:
            assert run.read(EX[f"r{n}"]) is (n in later)


def test_an_order_that_is_no_number_counts_as_none():
    shapes = IN_RULE.replace("sh:order 5", 'sh:order "x"') + _rule(RULES["path"])
    run = pyshacl_turbo._later_readers.Readers(
        _shapes(shapes), [], rules=True, validates=False, repeats=False
    ).after({EX.f})
    assert run.read(EX.q)
    assert not run.read(EX.unread)


@pytest.mark.parametrize("inplace", [False, True])
def test_the_public_functions_warn_too(inplace):
    def shapes():
        result = pyshacl_turbo.ShapesGraph(_shapes(IN_CONSTRAINT + COUNT))

        def function(data, node):
            data.add(NEW)
            return Literal(True)

        result.add_shacl_function(EX.f, function, (False,))
        return result

    def data():
        return Graph().parse(data=FACTS, format="turtle")

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for given in (data(), [data(), data()], FACTS):
            pyshacl_turbo.validate(given, shacl_graph=shapes(), advanced=True, inplace=inplace)
        program = pyshacl_turbo.compile_shapes(shapes(), advanced=True)
        program.validate(data(), inplace=inplace)
    assert [type(each.message) for each in caught] == [UnseenStatementWarning] * 4
    # The warning points at the code that called.
    assert {each.filename for each in caught} == {__file__}


def test_a_filter_for_both_warnings():
    assert issubclass(RemovedStatementWarning, ChangeByFunctionWarning)
    given = pyshacl_turbo.ShapesGraph(_shapes(IN_CONSTRAINT + COUNT))
    given.add_shacl_function(EX.f, lambda data, node: data.add(NEW) and Literal(True), (False,))
    with warnings.catch_warnings():
        warnings.simplefilter("error", ChangeByFunctionWarning)
        with pytest.raises(UnseenStatementWarning):
            pyshacl_turbo.validate(
                Graph().parse(data=FACTS, format="turtle"), shacl_graph=given, advanced=True
            )


class _Changing(CustomConstraintComponent):
    """A constraint component in Python that adds a statement."""

    def make_validator_for_shape(self, shape):
        return self

    def evaluate(self, executor, data, focus_value_nodes, path):
        data.add(NEW)
        return True, []


class _Picked:
    """A target type in Python that adds a statement."""

    @classmethod
    def check_params(cls, target_declaration):
        return True

    def bind(self, shape, target_declaration):
        return self

    def shacl_constraint_class(self):
        return SH.SPARQLTargetType

    def find_targets(self, data):
        data.add(NEW)
        return []


def test_a_target_type_can_change_what_a_constraint_reads():
    picked = "ex:P a sh:NodeShape ; sh:order 9 ; sh:target [ a ex:Picked ] ; sh:nodeKind sh:IRI . "

    def told(shapes):
        return _within(pyshacl_turbo, picked + shapes)[2]

    assert [type(each) for each in told(COUNT)] == [UnseenStatementWarning]
    # The rules have ended when validation looks for its targets.
    assert not told(_rule(RULES["path"], order=1))


@pytest.mark.parametrize("name", ["type", "other"])
def test_classes_are_read_without_their_names(name):
    predicate = {"type": RDF.type, "other": EX.other}[name]
    shapes = IN_CONSTRAINT + "ex:C a sh:NodeShape ; sh:targetClass ex:K ; sh:nodeKind sh:Literal ."
    told = _told(shapes, lambda data: data.add((EX.b, predicate, EX.K)))
    assert told == ([1] if name == "type" else [])


SECOND = IN_RULE.replace("ex:F", "ex:F2").replace("ex:called", "ex:called2")
SECOND = SECOND.replace("sh:order 5", "sh:order 7").replace("ex:f", "ex:g")
READ_BEFORE = _rule(RULES["path"], order=1)
READ_BETWEEN = _rule(RULES["path"], order=6)
READ_AFTER = _rule(RULES["path"]).replace("ex:R", "ex:R3").replace("ex:made", "ex:made3")
MAKES = _rule("a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:q ; sh:object ex:z", 6)
BLANK = BNode("mine")
SEQUENCES = {
    "added, then removed": (CHANGES["adds"], lambda data: data.remove(NEW)),
    "added twice": (CHANGES["adds"], CHANGES["adds"]),
    "removed, then added": (lambda data: data.remove(NEW), CHANGES["adds"]),
    "a blank node": (
        lambda data: (data.add((EX.a, EX.q, BLANK)), data.add((BLANK, EX.r, EX.z))),
        lambda data: data.remove((BLANK, None, None)),
    ),
}
RESULTS = {"validate": COUNT, "rules": ""}


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("iterate", [False, True])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
@pytest.mark.parametrize("sequence", SEQUENCES)
@pytest.mark.parametrize(
    "others",
    [
        "".join(each)
        for size in range(4)
        for each in itertools.combinations(
            [READ_BEFORE, READ_BETWEEN.replace("ex:R", "ex:R2"), READ_AFTER], size
        )
    ]
    + [MAKES],
)
def test_rules_see_what_functions_in_other_rules_did(others, sequence, call, inplace, iterate):
    first, second = SEQUENCES[sequence]
    shapes = IN_RULE + SECOND + others + RESULTS[call]

    def run(engine):
        def extend(graph):
            def function(data, node):
                second(data)
                return Literal(True)

            graph.add_shacl_function(EX.g, function, (False,))

        options = {"inplace": inplace, "iterate_rules": iterate, "extend": extend}
        return _run(engine, call, shapes, first, **options)

    *expected, _ = run(pyshacl)
    *found, told = run(pyshacl_turbo)
    # A statement that a rule makes too can stay, with a warning.
    assert found == expected or (others == MAKES and told)
    if others != MAKES:
        assert not told


def test_rules_of_the_same_order_give_one_of_the_results_of_pyshacl():
    # pySHACL runs them in an arbitrary order, so the later one can be either.
    shapes = IN_RULE + _rule(RULES["path"], order=5)
    answer, _, told = _run(pyshacl_turbo, "rules", shapes, CHANGES["adds"])
    called = {OLD, NEW, (EX.a, EX.called, Literal(True))}
    assert answer in (called, called | {(EX.a, EX.made, EX.z)})
    assert not told


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("sequence", SEQUENCES)
@pytest.mark.parametrize("place", [EX.graph, None])
@pytest.mark.parametrize("union", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
def test_named_graphs_get_nothing(call, union, place, sequence):
    first, second = SEQUENCES[sequence]

    def run(engine):
        data = Dataset(default_union=union)
        where = data.default_graph if place is None else data.graph(place)
        where.parse(data=FACTS, format="turtle")
        # Also there before, and only in a named graph.
        data.graph(EX.other).add((EX.b, EX.q, EX.z))
        runner = engine.validator.Validator
        if call == "rules":
            runner = engine.rule_expand_runner.RuleExpandRunner
        run = runner(
            engine.graph_abstraction.DataGraph.from_rdflib(data),
            shacl_graph=_shapes(IN_RULE + SECOND + READ_AFTER + COUNT),
            options={"advanced": True, "inplace": True, "logger": logging.getLogger(__name__)},
        )
        for name, change in (("f", first), ("g", second)):

            def function(graph, node, change=change):
                change(graph)
                graph.add((EX.b, EX.q, EX.z))
                return Literal(True)

            run.shacl_graph.add_shacl_function(EX[name], function, (False,))
        found = run.run()
        return call == "rules" or found[0], {
            (s, p, o, str(getattr(g, "identifier", g))) for s, p, o, g in data.quads()
        }

    with warnings.catch_warnings():
        warnings.simplefilter("error", ChangeByFunctionWarning)
        assert run(pyshacl_turbo) == run(pyshacl)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("iterate", [False, True])
def test_shapes_in_the_data_stay_as_they_were(iterate):
    # The function makes a shape stricter while it runs; that is only data by then.
    text = (
        IN_RULE
        + "ex:C a sh:NodeShape ; sh:targetNode ex:a ; sh:property ex:P . ex:P sh:path ex:p ."
    )

    def run(engine):
        change = lambda data: data.add((EX.P, SH.maxCount, Literal(0)))
        facts = PREFIXES + text + "ex:a ex:p ex:v ."
        return _run(engine, "validate", text, change, facts=facts, iterate_rules=iterate)

    answer, data, told = run(pyshacl_turbo)
    expected, other, _ = run(pyshacl)
    assert answer == expected == (True, [])
    # Each run has its own blank nodes for the shapes.
    assert {each for each in data if EX.P in each} == {each for each in other if EX.P in each}
    assert len(data) == len(other)
    assert not told


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_what_a_constraint_removes_of_what_a_rule_added_is_gone():
    checks = "ex:G a sh:NodeShape ; sh:targetNode ex:a ; sh:expression [ ex:g ( sh:this ) ] . "

    def run(engine):
        def extend(graph):
            def function(data, node):
                data.remove(NEW)
                return Literal(True)

            graph.add_shacl_function(EX.g, function, (False,))

        return _run(
            engine, "validate", IN_RULE + checks, CHANGES["adds"], extend=extend, inplace=True
        )

    assert run(pyshacl_turbo)[:2] == run(pyshacl)[:2]
    assert not run(pyshacl_turbo)[2]


CALL_G = "[ ex:g ( sh:this ) ]"
CONDITION = f"sh:condition [ a sh:NodeShape ; sh:expression {CALL_G} ]"
READS = "[ sh:path ex:q ]"


def _in_one_rule(*parts, kind="Triple", targets="ex:a", more=""):
    return f"""ex:F a sh:NodeShape ; sh:targetNode {targets} ; sh:order 5 ; sh:rule [
        a sh:{kind}Rule ; {" ; ".join(parts)} ] . {more} """


def _made(o=1, s="sh:this"):
    return f"sh:subject {s} ; sh:predicate ex:made ; sh:object {o}"


WITHIN = {
    "a condition, then the object": _in_one_rule(CONDITION, _made(READS)),
    "a condition, then CONSTRUCT": _in_one_rule(
        CONDITION, RULES["query"].removeprefix("a sh:SPARQLRule ; "), kind="SPARQL"
    ),
    # Both orders, because the order of the conditions of a rule is not fixed.
    "two conditions": _in_one_rule(
        CONDITION,
        "sh:condition [ a sh:NodeShape ; sh:property [ sh:path ex:q ; sh:minCount 1 ] ]",
        _made(),
    ),
    "the subject, then the object": _in_one_rule(_made(READS, CALL_G)),
    "a union": _in_one_rule(_made(f"[ sh:union ( {CALL_G} {READS} ) ]")),
    # Whichever comes first, the other one reads.
    "one node, then another": _in_one_rule(
        _made(f"[ sh:union ( {READS} {CALL_G} ) ]", "ex:a")
    ).replace("sh:targetNode ex:a", "sh:targetNode ex:a , ex:b"),
    "a component in the condition": _in_one_rule(
        "sh:condition ex:Checked",
        _made(READS),
        more="""ex:Checked a sh:NodeShape ; ex:check 1 .
        ex:Checks a sh:ConstraintComponent ; sh:parameter [ sh:path ex:check ] .""",
    ),
    "the target": _in_one_rule(_made(READS)).replace(
        "sh:targetNode ex:a", "sh:targetNode ex:a ; sh:target [ a ex:Picked ]"
    ),
}


def _within(engine, shapes, call="validate", first=CHANGES["nothing"], then=CHANGES["adds"], **kw):
    """The answer, the data and the warnings if `ex:g` or a component changes the data."""

    def extend(graph):
        def function(data, node):
            then(data)
            return EX.a if "sh:subject [ ex:g" in shapes else Literal(True)

        graph.add_shacl_function(EX.g, function, (False,))
        graph._shacl_target_types[str(EX.Picked)] = _Picked()
        if "ex:check" in shapes:
            (declared,) = graph.custom_constraints
            graph._custom_constraints = [
                _Changing(graph, declared.node, declared.parameters, [], [], [])
            ]

    return _run(engine, call, shapes, first, extend=extend, **kw)


def _reads_made(shapes):
    return shapes + _constraint("sh:property [ sh:path ex:made ; sh:maxCount 0 ]")


@pytest.mark.parametrize("call", ["validate", "rules"])
@pytest.mark.parametrize("form", WITHIN)
def test_what_a_rule_misses_of_its_own_functions_gives_a_warning(form, call):
    *_, told = _within(pyshacl_turbo, _reads_made(WITHIN[form]), call)
    assert [(type(each), each.count) for each in told] == [(UnseenStatementWarning, 1)]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_pyshacl_reads_it_in_the_same_rule():
    shapes = _reads_made(WITHIN["a condition, then the object"])
    assert _within(pyshacl, shapes)[0][0] is False


@pytest.mark.parametrize("call", ["validate", "rules"])
def test_what_a_rule_misses_that_its_own_function_takes_back_gives_a_warning(call):
    shapes = IN_RULE.replace("ex:F", "ex:F0").replace("sh:order 5", "sh:order 1")
    shapes += _reads_made(WITHIN["a condition, then the object"])
    options = {"first": CHANGES["adds"], "then": lambda data: data.remove(NEW)}
    *_, told = _within(pyshacl_turbo, shapes, call, **options)
    assert [(type(each), each.count) for each in told] == [(UnseenStatementWarning, 1)]


ADDS_AND_REMOVES = """ex:F a sh:NodeShape ; sh:targetNode ex:a ; sh:order 5 ; sh:rule [
    a sh:TripleRule ; sh:subject [ ex:h ( sh:this ) ] ; sh:predicate [ sh:union (
    [ sh:path ex:q ] [ ex:g ( sh:this ) ] ) ] ; sh:object 1 ] . """


def test_what_is_gone_when_the_rule_has_ended_can_have_been_missed_too():
    def extend(graph):
        def add(data, node):
            data.add((EX.a, EX.q, EX.made))
            return EX.a

        def remove(data, node):
            data.remove((EX.a, EX.q, EX.made))
            return EX.called

        graph.add_shacl_function(EX.h, add, (False,))
        graph.add_shacl_function(EX.g, remove, (False,))

    *_, told = _run(pyshacl_turbo, "rules", ADDS_AND_REMOVES, CHANGES["nothing"], extend=extend)
    assert [(type(each), each.count) for each in told] == [(UnseenStatementWarning, 1)]


NOT_WITHIN = {
    "the rule reads something else": (_in_one_rule(CONDITION, _made("[ sh:path ex:p ]")), NEW),
    "another rule reads it": (_in_one_rule(CONDITION, _made()) + _rule(RULES["path"]), NEW),
    "a class that nothing reads": (_in_one_rule(CONDITION, _made()), (EX.a, RDF.type, EX.K)),
    "the target was read before": (
        _in_one_rule(CONDITION, _made()).replace("sh:targetNode ex:a", "sh:targetSubjectsOf ex:p"),
        (EX.a, EX.p, EX.z),
    ),
}


@pytest.mark.parametrize("case", NOT_WITHIN)
def test_no_warning_if_the_rule_itself_cannot_read_it(case):
    shapes, statement = NOT_WITHIN[case]
    assert not _within(pyshacl_turbo, shapes, "rules", then=lambda data: data.add(statement))[2]


CLASS = "sh:condition [ a sh:NodeShape ; sh:class ex:K ]"


def test_a_class_is_read_without_its_name_in_the_same_rule():
    def change(data):
        data.add((EX.a, RDF.type, EX.K))

    shapes = _in_one_rule(CONDITION, CLASS, _made())
    assert len(_within(pyshacl_turbo, shapes, "rules", then=change)[2]) == 1


NOT_APPLIED = {
    "condition": """ex:F a sh:NodeShape ; sh:targetNode ex:a ; sh:order 5 ; sh:rule [
        a sh:TripleRule ; sh:order 5 ; sh:condition [ a sh:NodeShape ; sh:expression
        [ ex:g ( sh:this ) ] ] ; sh:subject sh:this ; sh:predicate ex:called ; sh:object 1 ] . """,
    "target": """ex:F a sh:NodeShape ; sh:target [ a ex:Picked ] ; sh:order 5 ; sh:rule [
        a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:called ; sh:object 1 ] . """,
}


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
@pytest.mark.parametrize("reader", ["", *RULES])
@pytest.mark.parametrize("place", NOT_APPLIED)
def test_a_rule_that_applies_to_no_node_can_change_the_data(place, reader, call, inplace):
    shapes = NOT_APPLIED[place] + (_rule(RULES[reader]) if reader else "") + RESULTS[call]

    def run(engine):
        def extend(graph):
            def function(data, node):
                data.add(NEW)
                return Literal(False)

            graph.add_shacl_function(EX.g, function, (False,))
            graph._shacl_target_types[str(EX.Picked)] = _Picked()

        change = CHANGES["nothing"]
        return _run(engine, call, shapes, change, extend=extend, inplace=inplace)

    *expected, _ = run(pyshacl)
    *found, told = run(pyshacl_turbo)
    assert found == expected
    assert (EX.a, EX.q, EX.z) in found[1] or not inplace
    assert not told


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_the_next_function_sees_what_the_engine_has_no_place_for():
    about_a_literal, seen = (Literal("x"), EX.q, EX.z), {}

    def run(engine):
        def extend(graph):
            def function(data, node):
                seen[engine] = (about_a_literal[0], None, None) in data
                return Literal(True)

            graph.add_shacl_function(EX.g, function, (False,))

        return _run(
            engine,
            "rules",
            IN_RULE + SECOND,
            lambda data: data.add(about_a_literal),
            extend=extend,
        )[0]

    run(pyshacl)
    run(pyshacl_turbo)
    assert seen == {pyshacl: True, pyshacl_turbo: True}


def _seen_by_a_later_function(engine, shapes, call, **options):
    """What `ex:g` sees of the statement that `ex:f` has removed, and the warnings."""
    seen = []

    def extend(graph):
        def function(data, node):
            seen.append(OLD in data)
            return Literal(True)

        graph.add_shacl_function(EX.g, function, (False,))

    *_, told = _run(engine, call, shapes, CHANGES["removes"], extend=extend, **options)
    return seen, [type(each) for each in told]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
def test_a_later_function_does_not_get_what_an_earlier_one_removed(call, inplace):
    # The first rule makes a statement, so the next function gets a new copy of the data.
    shapes = IN_RULE + SECOND
    expected, _ = _seen_by_a_later_function(pyshacl, shapes, call, inplace=inplace)
    found, told = _seen_by_a_later_function(pyshacl_turbo, shapes, call, inplace=inplace)
    assert found == expected == [False]
    # The result still has it.
    assert told == [RemovedStatementWarning]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
def test_a_function_that_removes_and_adds_in_turn_goes_on_where_it_was(call, inplace):
    """The first rule calls it once and the second one twice, so the statement is gone."""

    def turn(data):
        (data.remove if OLD in data else data.add)(OLD)

    shapes = _in_one_rule(CONDITION, _made()) + IN_RULE.replace("ex:F", "ex:F2").replace(
        "sh:order 5", "sh:order 7"
    ).replace("sh:subject", f"{CONDITION} ; sh:subject").replace("ex:f", "ex:g")

    def run(engine):
        return _within(engine, shapes + COUNT, call, then=turn, inplace=inplace)

    *expected, _ = run(pyshacl)
    *found, told = run(pyshacl_turbo)
    # The statement stays, and constraints read it.
    assert found != expected and told


@pytest.mark.parametrize(
    "makes",
    [
        "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:p ; sh:object ex:v",
        "a sh:TripleRule ; sh:subject sh:this ; sh:predicate [ sh:union ( ex:p ) ] ; sh:object ex:v",
        """a sh:SPARQLRule ; sh:prefixes <http://e/> ;
        sh:construct "CONSTRUCT { $this ex:p ex:v } WHERE { }" """,
    ],
)
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("call", ["validate", "rules"])
def test_a_later_function_can_miss_that_a_rule_made_it_again(call, inplace, makes):
    shapes = IN_RULE + _rule(makes, order=6) + SECOND
    _, told = _seen_by_a_later_function(pyshacl_turbo, shapes, call, inplace=inplace)
    assert told == [RemovedStatementWarning]


def test_it_counts_only_if_the_rule_runs_between_the_functions():
    # Without `inplace`, validate() has no result in which the statement could stay.
    again = SECOND.replace("ex:g", "ex:f")
    makes = "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:p ; sh:object ex:v"

    def told(shapes, **options):
        return _told(shapes, CHANGES["removes"], **options)

    assert told(IN_RULE + again + _rule(makes, order=6)) == [1]
    assert not told(IN_RULE + again + _rule(makes, order=4))
    assert not told(IN_RULE + again + _rule(makes, order=8))
    assert not told(IN_RULE + _rule(makes, order=6))
    # A constraint runs after all rules.
    called = IN_CONSTRAINT.replace("ex:F", "ex:F4")
    assert told(IN_RULE + again + _rule(makes, order=8) + called) == [1]
    # Repeated, the rules of one shape run after each other in both orders.
    one = IN_RULE.removesuffix(". ") + f"; sh:rule [ {makes} ; sh:order 1 ] . "
    assert not told(one)
    assert told(one, iterate_rules=True) == [1]


# `_native` is no documented name, but it leads to the graph, in pySHACL too.
SCRIPT = """
function change($data) {
    $data._native.inner.update("DELETE { ?s <http://e/p> ?o } WHERE { ?s <http://e/p> ?o }");
}
function target() { change($data); return [TermFactory.namedNode("http://e/a")]; }
function rule($this) { change($data); return []; }
"""
IN_JAVASCRIPT = {
    "a target": """ex:J a sh:NodeShape ; sh:target [ a sh:JSTarget ; LIBRARY ;
        sh:jsFunctionName "target" ] ; sh:order 5 ; sh:rule [ a sh:TripleRule ;
        sh:subject sh:this ; sh:predicate ex:called ; sh:object 1 ] . """,
    "a target type": """ex:J a sh:NodeShape ; sh:target [ a ex:Type ] ; sh:order 5 ; sh:rule [
        a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:called ; sh:object 1 ] .
        ex:Type a sh:JSTargetType ; rdfs:subClassOf sh:Target ; LIBRARY ;
        sh:jsFunctionName "target" . """,
    "a rule": """ex:J a sh:NodeShape ; sh:targetNode ex:a ; sh:order 5 ; sh:rule [ a sh:JSRule ;
        LIBRARY ; sh:jsFunctionName "rule" ] . """,
}


@pytest.mark.parametrize("place", IN_JAVASCRIPT)
def test_what_javascript_removes_gives_a_warning_too(place, tmp_path):
    pytest.importorskip("pyduktape2")
    file = tmp_path / "changes.js"
    file.write_text(SCRIPT)
    library = f'sh:jsLibrary [ sh:jsLibraryURL "{file.as_uri()}"^^xsd:anyURI ]'
    shapes = IN_JAVASCRIPT[place].replace("LIBRARY", library)

    def told(shapes):
        return _told(shapes, CHANGES["nothing"], js=True)

    assert told(shapes + COUNT) == [1]
    assert not told(shapes)


def test_the_engine_takes_each_statement_that_it_has_a_place_for_once():
    changes, about_a_literal = Changes(), (Literal("x"), EX.q, EX.z)
    changes.add(NEW, new=True)
    changes.add(OLD, new=False)
    changes.add(about_a_literal, new=True)
    changes.ended(EX.f)
    assert changes.take() == ([NEW], [])
    assert changes.take() == ([], [])
    changes.remove([NEW])
    changes.add(NEW, new=True)
    assert changes.take() == ([], [])
    changes.remove([NEW])
    changes.ended(EX.f)
    assert changes.take() == ([], [NEW])


def test_a_host_gives_only_what_functions_have_changed():
    host = ExtensionHost(pyshacl_turbo.ShapesGraph(_shapes("")))
    assert host.take_changes() == ([], [])
    host.changes = Changes()
    host.changes.add(NEW, new=True)
    (added,), removed = host.take_changes()
    assert [each[1] for each in added] == [str(term) for term in NEW]
    assert not removed
