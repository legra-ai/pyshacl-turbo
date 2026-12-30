# ADR 0052: Offer the functions of a shapes graph to RDFLib's queries

Status: Accepted

The engine evaluates a `sh:SPARQLFunction` itself (ADR 0042). A function, target type
or constraint component in Python gets the data as a graph of RDFLib, and its queries run in RDFLib. RDFLib looks up
functions in one table for the whole process, and an unknown function makes a `FILTER` false
without a message. So the functions of the shapes graph must be in that table while such code
can run, as in pySHACL.

The table has one entry for each name, whatever the number of validations that use it. The
entry finds the function when it is called:

1. the function of the validation that runs in this context, innermost first, for a
   validation that a function of another validation starts;
2. the function that the program itself has registered under that name;
3. the function of the only validation that is running;
4. otherwise a `ReportableRuntimeError`. A guess could give a wrong answer without a message.

A query in another thread has no context, so it starts at step 2. A program that uses its own
function must not notice that a validation runs elsewhere.

The last validation that uses a name puts the program's function back. It leaves the table
alone if the program has changed the entry in the meantime.

An error inside such a function must reach the caller. RDFLib treats a `SPARQLError` in an
expression as "no value", can lose a `KeyError`, and `list()` of a result loses a `TypeError`,
so those three become a `ReportableRuntimeError`. Only an argument or result without a value
is an error of the expression.

Nothing is registered without `advanced=True`, or if the engine needs no code in Python for
the validation.
