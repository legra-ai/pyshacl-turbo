"""Files and streams that can be read only once: one call reads each of them once.

One call can need the same input for the shapes, for the data and for the check of the shapes
themselves. An open file is at its end after the first of these. The others would then find
nothing, and data without anything in it conforms.
"""

import stat
from functools import wraps
from pathlib import Path

# The arguments that can be the name of a file.
_NAMED = {"data_graph", "data_graphs", "shacl_graph", "ont_graph"}


class Source:
    """The content of an open file or stream. Everyone who reads it gets all of it."""

    # Whether the caller gave a name, whose suffix can tell the format.
    is_named = False

    def __init__(self, stream):
        # Like pySHACL, from the start, also if some of it has been read before. It leaves the
        # file there too.
        if getattr(stream, "closed", False):
            raise RuntimeError("Error opening graph from source: it is closed.")
        seekable = _seekable(stream)
        if seekable:
            stream.seek(0)
        self._content = stream.read()
        if seekable:
            stream.seek(0)
        self.name = getattr(stream, "name", None)

    @classmethod
    def of_path(cls, path):
        with path.open("rb") as stream:
            source = cls(stream)
        source.name = str(path)
        source.is_named = True
        return source

    def read(self):
        return self._content


def _seekable(stream):
    seekable = getattr(stream, "seekable", None)
    return seekable() if callable(seekable) else hasattr(stream, "seek")


def is_stream(value):
    return callable(getattr(value, "read", None))


def _pipe(value):
    """The path that this names, if it is no ordinary file, such as /dev/stdin or a pipe.

    An ordinary file is read again where it is needed, so its text isn't kept.
    """
    if not isinstance(value, (str, Path)) or "\n" in str(value):
        return None
    path = Path(value)
    try:
        mode = path.stat().st_mode
    except (OSError, ValueError):
        # No path, or none that exists: loading it gives the error.
        return None
    # On macOS, a file that is given as standard input continues where it was read last.
    special = path.is_absolute() and path.parts[1] in ("dev", "proc")
    return path if special or not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)) else None


def reads_once(function):
    """Read the streams among the arguments before anything else happens.

    An object that is given twice, for example as data and as shapes, is read once too.
    """

    @wraps(function)
    def reading(*args, **kwargs):
        sources = {}

        def source(value, named):
            if isinstance(value, (list, tuple)):
                items = [source(item, named) for item in value]
                return items if any(map(is_stream, items)) else value
            if isinstance(value, Source):
                return value
            path = _pipe(value) if named else None
            if path is None and not is_stream(value):
                return value
            key = id(value) if path is None else path.resolve()
            if key not in sources:
                sources[key] = Source(value) if path is None else Source.of_path(path)
            return sources[key]

        # Only the first argument without a name can be a file.
        args = [source(value, index == 0) for index, value in enumerate(args)]
        kwargs = {name: source(value, name in _NAMED) for name, value in kwargs.items()}
        return function(*args, **kwargs)

    return reading
