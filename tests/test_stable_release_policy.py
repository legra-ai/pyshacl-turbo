"""Publication versions use three numeric components and automatic patch increments."""

import importlib.util
import os
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def release_metadata():
    path = Path(__file__).resolve().parents[1] / "scripts/release_project_inputs.py"
    spec = importlib.util.spec_from_file_location("release_project_inputs", path)
    authority = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(authority)
    return authority.read_release_metadata(ROOT, os.environ)


class StableReleasePolicyTests(unittest.TestCase):
    def version(self):
        return tomllib.loads(release_metadata()["pyproject.toml"].decode())["project"]["version"]

    def test_next_publication_has_a_stable_three_component_version(self):
        self.assertRegex(self.version(), r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")

    def test_release_plan_and_preparation_both_use_patch_increments(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text()
        self.assertEqual(re.findall(r"release-bump: (\w+)", workflow), ["patch", "patch"])

    def test_lock_matches_the_project_version(self):
        lock = tomllib.loads(release_metadata()["uv.lock"].decode())
        package = next(p for p in lock["package"] if p["name"] == "pyshacl-turbo")
        self.assertEqual(package["version"], self.version())


if __name__ == "__main__":
    unittest.main()
