# ADR 0052: Offer the functions of a shapes graph to RDFLib's queries

Status: Accepted

The engine evaluates a `sh:SPARQLFunction` itself (ADR 0042). A function, target type
or constraint component in Python gets the data as a graph of RDFLib, and its queries run in RDFLib. An unknown
function makes a `FILTER` false there without a message. So these queries must find the functions
of the shapes graph, as in pySHACL.

pySHACL registers them in the one table of functions that RDFLib has for the whole process. This
package never changes that table. It belongs to the program: other threads and other validations
look there, and so does the engine, which refuses a function registered with `raw=True`.

Instead, the functions belong to the graph that the callback gets:

1. RDFLib asks the store of a graph to answer a query or update, and answers it itself after a
   `NotImplementedError`. The store of that graph has a `query` and an `update` of its own
   (`StoreQueries`), so each graph over the store has the functions. The classes of the graph and
   the store stay RDFLib's.
2. RDFLib's translation of a query has an `Expr` for each call, and its `_evalfn` looks in the
   table. In a copy of the translation, the calls of the shapes' functions get another `_evalfn`.
   All other calls keep theirs.
3. A query that names none of them is left to RDFLib as it is. A function is prepared when a query
   names it, because shapes can declare many and use few.

`clone()` and `cbd()` of the data make a graph with another store, and pass the functions on.
A graph that the program makes itself does not have them, and RDFLib gives no way to notice that
without changing its table or its code. The documentation says so, with what to do instead.

A validation that a function starts also finds the functions of the one around it. Its own
come first.

Step 2 depends on the form of RDFLib's translation. Another form must not lead to queries that
find nothing, so the first use in a process evaluates a small query with a call in each kind of
place, and stops with an error that names the version of RDFLib if one of them is missed. CI also
runs the tests with the newest versions that the package allows.

An error inside such a function must reach the caller. RDFLib treats a `SPARQLError` in an
expression as "no value", can lose a `KeyError`, and `list()` of a result loses a `TypeError` with
all rows. So whatever goes wrong between reading the arguments and returning the value becomes a
`ReportableRuntimeError`. Only an argument or a result without a value is an error of the
expression, which counts for its row only (SPARQL 1.1, 17.2).

Nothing of this happens without `advanced=True`. RDFLib's SPARQL engine is loaded only for a query.
