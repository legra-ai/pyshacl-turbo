# ADR 0044: Native DataGraph views and runner ownership

Status: Accepted

Extend ADR 0040 to recognize the actual rdflib-turbo Graph and StoreDataset
classes. A marker attribute alone does not authorize foreign native stores.
Wrappers retain the same owner and exact selected scope. Independent clones
use the provider's native scoped copy, preserving contexts and empty domains;
they must not serialize the base into RDFLib or construct a second interpreter.

Public runners dispatch through the existing borrowed validation and rule
protocol on the underlying native graph. With `inplace=False`, a runner that adds
rules, inference or an ontology works on a native copy of that graph, because
`target_graph` must have the result and the caller's graph must stay unchanged. It
never takes the ordinary RDF transport path. Ordinary
RDFLib views retain their existing behavior. Unsupported native clone renaming
fails explicitly until the provider exposes an exact scoped rename operation.
