"""The DEMETER shapes that `bad_test_070` and its audit validate with (ADR 0018).

DEMETER's repository has no licence, so ours has no copy. One download serves a whole
CI job; the file stays in the job's temporary folder.
"""

import hashlib
import os
import time
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

SHAPES = (
    "https://raw.githubusercontent.com/rapw3k/DEMETER/"
    "94762b9b0645f3b97dee675b15ee6278145a818b/models/SHACL/demeterAgriProfile-SHACL.ttl"
)
SHAPES_SHA256 = "ac57e99d7da5c9e87651cd424fd41f9db78659084dc8720d252d7c7f28906610"
FILE_VARIABLE = "PYSHACL_TURBO_FIXTURE_SHAPES"
PAUSES = (2, 5, 15, 30, 60)


def _verified(shapes):
    if hashlib.sha256(shapes).hexdigest() != SHAPES_SHA256:
        raise RuntimeError(f"The checksum of the pinned shapes changed: {SHAPES}")
    return shapes


def download():
    """The shapes; tries again when the server is busy, down or out of reach."""
    for pause in (*PAUSES, None):
        try:
            with urlopen(SHAPES, timeout=30) as response:
                shapes = response.read()
        except (OSError, HTTPException) as error:
            if isinstance(error, HTTPError) and error.code != 429 and error.code < 500:
                raise
            if pause is None:
                raise RuntimeError(
                    f"The server of the pinned shapes is not available. Tried "
                    f"{len(PAUSES) + 1} times: {SHAPES}. Last answer: {error}"
                ) from error
            print(f"{error}; next attempt for {SHAPES} in {pause} s", flush=True)
            time.sleep(pause)
        else:
            return _verified(shapes)


def load():
    """The shapes from the file that the job has downloaded, or else from the web."""
    path = os.environ.get(FILE_VARIABLE)
    return _verified(Path(path).read_bytes()) if path else download()
