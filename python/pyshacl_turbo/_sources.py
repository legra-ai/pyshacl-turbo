"""Open files and streams as input: each is read once, whatever needs its content.

One call can need the same input for the shapes, for the data and for the check of the shapes
themselves. An open file is at its end after the first of these. The others would then find
nothing, and data without anything in it conforms.
"""

from functools import wraps


class Source:
    """The content of an open file or stream. Everyone who reads it gets all of it."""

    def __init__(self, stream):
        # Like pySHACL, from the start, also if some of it has been read before. It leaves the
        # file there too.
        seekable = _seekable(stream)
        if seekable:
            stream.seek(0)
        self._content = stream.read()
        if seekable:
            stream.seek(0)
        self.name = getattr(stream, "name", None)

    def read(self):
        return self._content


def _seekable(stream):
    seekable = getattr(stream, "seekable", None)
    return seekable() if callable(seekable) else hasattr(stream, "seek")


def is_stream(value):
    return callable(getattr(value, "read", None))


def reads_once(function):
    """Read the open files among the arguments before anything else happens.

    An object that is given twice, for example as data and as shapes, is read once too.
    """

    @wraps(function)
    def reading(*args, **kwargs):
        sources = {}

        def source(value):
            if isinstance(value, (list, tuple)) and any(is_stream(item) for item in value):
                return [source(item) for item in value]
            if not is_stream(value) or isinstance(value, Source):
                return value
            if id(value) not in sources:
                sources[id(value)] = Source(value)
            return sources[id(value)]

        args = [source(value) for value in args]
        return function(*args, **{name: source(value) for name, value in kwargs.items()})

    return reading
