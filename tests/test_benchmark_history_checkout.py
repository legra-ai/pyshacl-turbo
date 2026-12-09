"""History publication reads metadata without downloading immutable report blobs."""

import base64
import json

import pytest
from test_benchmark_history import artifacts, module


@pytest.mark.parametrize("existing_run", [False, True])
def test_filtered_checkout_preserves_unread_history_and_rejects_republication(
    tmp_path, existing_run
):
    bench = module()
    source, checkout = tmp_path / "source", tmp_path / "checkout"
    source.mkdir()
    bench.run("git", "init", "--quiet", "--initial-branch=benchmark-results", source)
    for key, value in (
        ("user.name", "Fixture"),
        ("user.email", "fixture@example.invalid"),
        ("uploadpack.allowFilter", "true"),
        ("uploadpack.allowAnySHA1InWant", "true"),
    ):
        bench.run("git", "-C", source, "config", key, value)
    (source / ".benchmark-history-format.json").write_text(json.dumps(bench.FORMAT))
    (source / "history.json").write_text("[]\n")
    old_path = "runs/123-1/report.gz" if existing_run else "runs/122-1/report.gz"
    old = source / old_path
    old.parent.mkdir(parents=True)
    old.write_bytes(b"immutable historical report\n" * 10000)
    bench.run("git", "-C", source, "add", ".")
    tree = bench.run("git", "-C", source, "write-tree")
    head = bench.run(
        "git",
        "-C",
        source,
        "commit-tree",
        tree,
        "-m",
        "test(history): seed immutable report fixture",
    )
    bench.run("git", "-C", source, "update-ref", "HEAD", head)
    old_blob = bench.run("git", "-C", source, "rev-parse", f"HEAD:{old_path}")

    if existing_run:
        with pytest.raises(ValueError, match="Run already exists"):
            bench.clone_history(source.as_uri(), checkout, "123-1")
        return

    bench.clone_history(source.as_uri(), checkout, "123-1")
    assert not (checkout / "runs").exists()
    assert json.loads((checkout / "history.json").read_text()) == []
    missing = bench.run("git", "-C", checkout, "rev-list", "--objects", "--missing=print", "HEAD")
    assert f"?{old_blob}" in missing.splitlines()
    inputs = tmp_path / "input"
    artifacts(inputs)
    bench.stage_reports(inputs, checkout, "123-1", "https://github.com/example/run/123")
    change = [{"path": "history.json", "contents": base64.b64encode(b"[]\n").decode()}]
    expected = bench.expected_tree(checkout, head, change)
    assert expected == tree
    assert bench.run("git", "-C", checkout, "rev-parse", f"{expected}:{old_path}") == old_blob
    missing_after = bench.run(
        "git", "-C", checkout, "rev-list", "--objects", "--missing=print", "HEAD"
    )
    assert f"?{old_blob}" in missing_after.splitlines()
