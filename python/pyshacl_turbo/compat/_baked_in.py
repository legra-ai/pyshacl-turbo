"""pySHACL's offline copies of the SHACL, SHACL-SHACL, schema.org and DASH graphs."""

from pathlib import Path

from pyshacl_turbo.compat.rdfutil.load import add_baked_in

ASSETS = Path(__file__).resolve().parents[1] / "assets"

BAKED_IN = {
    "shacl.ttl": ("http://www.w3.org/ns/shacl", "https://www.w3.org/ns/shacl"),
    "shacl-shacl.ttl": ("http://www.w3.org/ns/shacl-shacl", "https://www.w3.org/ns/shacl-shacl"),
    "schema.ttl.gz": ("http://datashapes.org/schema", "https://datashapes.org/schema"),
    "dash.ttl": ("http://datashapes.org/dash", "https://datashapes.org/dash"),
}
"""Each asset and the graph IRIs that resolve to it (plus the ``.ttl`` spelling of the first)."""


def assign_baked_in():
    """Register the bundled graphs with ``get_rdf_from_web``, as pySHACL does.

    pySHACL registers pickled RDFLib stores; these are the same graphs in Turtle.
    """
    for asset, (http_iri, https_iri) in BAKED_IN.items():
        path = str(ASSETS / asset)
        for iri in (http_iri, https_iri, http_iri + ".ttl"):
            add_baked_in(iri, path)
