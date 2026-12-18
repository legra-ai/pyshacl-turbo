var EX = "http://example.org/";

function markLabelled($this) {
	var it = $data.find($this, TermFactory.namedNode(EX + "label"), null);
	var found = it.next();
	it.close();
	if (!found) {
		return null;
	}
	return [
		[$this, TermFactory.namedNode(EX + "labelled"), TermFactory.literal("true", TermFactory.namedNode("http://www.w3.org/2001/XMLSchema#boolean"))]
	];
}
