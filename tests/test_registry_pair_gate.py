"""Publication requires declared registry companions, independently of Git dev sources."""

import importlib.util
import subprocess
import zipfile
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_gate():
    path = ROOT / "scripts/check_registry_pair.py"
    assert path.is_file(), "the publisher needs a registry-only installed-wheel gate"
    spec = importlib.util.spec_from_file_location("check_registry_pair", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def wheel(tmp_path, requirement='rdflib-turbo==0.2.0a7; extra == "test"'):
    archive = tmp_path / "pyshacl_turbo-0.5.1-py3-none-any.whl"
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr(
            "pyshacl_turbo-0.5.1.dist-info/METADATA",
            "Metadata-Version: 2.4\nName: pyshacl-turbo\nVersion: 0.5.1\n"
            f"Provides-Extra: test\nRequires-Dist: {requirement}\n",
        )
    return archive


def fake_uv(monkeypatch, gate, source, *, fail=False):
    commands = []

    def run(command, **kwargs):
        command = list(map(str, command))
        commands.append((command, kwargs["env"]))
        if "add" in command:
            if fail:
                return subprocess.CompletedProcess(command, 1, "", "No matching distribution")
            project = Path(command[command.index("--directory") + 1])
            project.mkdir(exist_ok=True)
            selected = next(
                (
                    value.split("==", 1)[1]
                    for value in command
                    if value.startswith("rdflib-turbo==")
                ),
                "0.2.0a7",
            )
            (project / "uv.lock").write_text(
                f'version = 1\n[[package]]\nname = "rdflib-turbo"\nversion = "{selected}"\nsource = {source}\n'
            )
        return subprocess.CompletedProcess(command, 0, "pair compatible", "")

    # Process launching itself is mocked; do not install its process-wide
    # macOS guard into unrelated tests in this pytest interpreter.
    monkeypatch.setattr(gate, "install", lambda: None)
    monkeypatch.setattr(gate.subprocess, "run", run)
    return commands


def test_fresh_registry_environment_cannot_inherit_dev_sources(tmp_path, monkeypatch):
    gate = load_gate()
    artifact = wheel(tmp_path)
    monkeypatch.setenv("UV_INDEX", "https://untrusted.invalid/simple")
    monkeypatch.setenv("UV_PROJECT_ENVIRONMENT", "/unrelated/environment")
    monkeypatch.setenv("PYTHONPATH", "/unrelated/source")
    monkeypatch.setenv("PIP_INDEX_URL", "https://untrusted.invalid/simple")
    commands = fake_uv(monkeypatch, gate, '{ registry = "https://pypi.org/simple" }')
    gate.verify(artifact)
    add, env = next((command, env) for command, env in commands if "add" in command)
    assert str(artifact.resolve()) in add
    assert "--no-sync" in add and "--refresh" in add
    assert add[add.index("--extra") + 1] == "test"
    assert add[add.index("--default-index") + 1] == "https://pypi.org/simple"
    assert "UV_INDEX" not in env and "UV_PROJECT_ENVIRONMENT" not in env
    assert "PYTHONPATH" not in env and "PIP_INDEX_URL" not in env
    assert env["UV_NO_BUILD"] == "1"
    assert any("sync" in command and "--locked" in command for command, _ in commands)
    assert commands[-1][0][-2:] == ["-c", gate.PROBE]
    assert "-I" in commands[-1][0]


@pytest.mark.parametrize(
    "source",
    [
        '{ git = "https://example.invalid/runtime#123" }',
        '{ path = "/candidate/runtime.whl" }',
        '{ registry = "https://mirror.invalid/simple" }',
    ],
)
def test_non_registry_provider_fails_before_import(tmp_path, monkeypatch, source):
    gate = load_gate()
    commands = fake_uv(monkeypatch, gate, source)
    with pytest.raises(ValueError, match="PyPI registry"):
        gate.verify(wheel(tmp_path))
    assert not any("-c" in command for command, _ in commands)


def test_unavailable_declared_version_aborts_before_probe(tmp_path, monkeypatch):
    gate = load_gate()
    commands = fake_uv(monkeypatch, gate, "{}", fail=True)
    with pytest.raises(RuntimeError, match="No matching distribution"):
        gate.verify(wheel(tmp_path))
    assert not any("sync" in command or "-c" in command for command, _ in commands)


def test_direct_url_runtime_requirement_is_rejected(tmp_path):
    gate = load_gate()
    with pytest.raises(ValueError, match="registry requirement"):
        gate.verify(wheel(tmp_path, "rdflib-turbo @ https://example.invalid/candidate.whl"))


def test_receipt_mode_retains_the_actual_registry_probe_record(tmp_path, monkeypatch):
    gate = load_gate()
    fake_uv(monkeypatch, gate, '{ registry = "https://pypi.org/simple" }')
    original = gate.run
    record = '{"provider":"0.2.0a9","engine_source":"crates/engine"}'

    def run(command, environment):
        if "-c" in command:
            assert command[-1] == gate.PROBE + gate.RECEIPT_PROBE
            return '{"canonical":"0.6.1"}\n' + record
        return original(command, environment)

    monkeypatch.setattr(gate, "run", run)
    assert gate.verify(wheel(tmp_path), receipt=True) == {
        "provider": "0.2.0a9",
        "engine_source": "crates/engine",
    }


def test_publication_depends_on_registry_pair_before_any_tagging():
    workflow = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())
    jobs = workflow["jobs"]
    assert "test" in jobs["publish"]["needs"]
    steps = jobs["test"]["steps"]
    guard = next(step for step in steps if "check_registry_pair.py" in step.get("run", ""))
    inventory = next(step for step in steps if "check-build" in step.get("run", ""))
    assert steps.index(inventory) < steps.index(guard)
    assert "refs/heads/main" in guard["if"] and "release" in guard["if"]
    assert "continue-on-error" not in guard
    assert "*-py3-none-any.whl" in guard["run"]


@pytest.mark.parametrize("canonical,provider", [(None, None), ("candidate", "older")])
def test_installed_probe_rejects_missing_or_different_fingerprints(
    tmp_path, monkeypatch, canonical, provider
):
    import runpy
    import sys
    from types import SimpleNamespace

    gate = load_gate()
    monkeypatch.setitem(
        sys.modules,
        "pyshacl_turbo",
        SimpleNamespace(_native=SimpleNamespace(SHACL_ENGINE_FINGERPRINT=canonical)),
    )
    monkeypatch.setitem(
        sys.modules,
        "rdflib_turbo",
        SimpleNamespace(_native=SimpleNamespace(SHACL_ENGINE_FINGERPRINT=provider)),
    )
    with pytest.raises(RuntimeError, match="different SHACL engine"):
        probe = tmp_path / "probe.py"
        probe.write_text(gate.BASE_PROBE)
        runpy.run_path(str(probe))


def test_installed_probe_requires_the_actual_protocol(tmp_path, monkeypatch):
    import runpy
    import sys
    from types import SimpleNamespace

    gate = load_gate()
    monkeypatch.setitem(
        sys.modules,
        "pyshacl_turbo",
        SimpleNamespace(_native=SimpleNamespace(SHACL_ENGINE_FINGERPRINT="same")),
    )
    monkeypatch.setitem(
        sys.modules,
        "rdflib_turbo",
        SimpleNamespace(
            _native=SimpleNamespace(SHACL_ENGINE_FINGERPRINT="same", SHARED_SHACL_PROTOCOL=2)
        ),
    )
    probe = tmp_path / "probe.py"
    probe.write_text(gate.BASE_PROBE)
    with pytest.raises(RuntimeError, match="protocol 1"):
        runpy.run_path(str(probe))


def test_newly_published_companion_invalidates_cached_empty_index(tmp_path, monkeypatch):
    import hashlib
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    gate = load_gate()
    provider_name = "rdflib_turbo-0.1.0a2-py3-none-any.whl"
    provider = tmp_path / provider_name
    consumer = tmp_path / "pyshacl_turbo-0.1.0a2-py3-none-any.whl"
    for archive, name, requirement in [
        (provider, "rdflib_turbo", ""),
        (consumer, "pyshacl_turbo", 'Requires-Dist: rdflib-turbo==0.1.0a2; extra == "test"\n'),
    ]:
        info = f"{name}-0.1.0a2.dist-info"
        with zipfile.ZipFile(archive, "w") as output:
            output.writestr(
                f"{info}/METADATA",
                f"Metadata-Version: 2.4\nName: {name}\nVersion: 0.1.0a2\n"
                f"Provides-Extra: test\n{requirement}\n",
            )
            output.writestr(
                f"{info}/WHEEL",
                "Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n",
            )
            output.writestr(f"{info}/RECORD", "")
    state = {"published": False, "reads": 0}

    class Index(BaseHTTPRequestHandler):
        def do_GET(self):
            self.serve(body=True)

        def do_HEAD(self):
            self.serve(body=False)

        def serve(self, *, body):
            if self.path == "/simple/rdflib-turbo/":
                state["reads"] += 1
                link = ""
                if state["published"]:
                    digest = hashlib.sha256(provider.read_bytes()).hexdigest()
                    link = f'<a href="/{provider.name}#sha256={digest}">{provider.name}</a>'
                payload = f"<!doctype html><html><body>{link}</body></html>".encode()
                content_type = "text/html"
            elif self.path == f"/{provider.name}":
                payload = provider.read_bytes()
                content_type = "application/octet-stream"
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Cache-Control", "max-age=3600")
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            if body:
                self.wfile.write(payload)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Index)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    real_run = gate.run

    def run_in_fixture_cache(command, environment):
        environment = dict(environment, UV_CACHE_DIR=str(tmp_path / "uv-cache"))
        return real_run(command, environment)

    monkeypatch.setattr(gate, "run", run_in_fixture_cache)
    monkeypatch.setattr(gate, "INDEX", f"http://127.0.0.1:{server.server_port}/simple/")
    monkeypatch.setattr(
        gate,
        "PROBE",
        "from importlib.metadata import version; assert version('rdflib-turbo') == '0.1.0a2'",
    )
    # The real uv subprocesses need ADR0006's safe launcher. Restore its global
    # state afterward so independent tooling tests keep their own launch policy.
    monkeypatch.setattr(subprocess, "Popen", subprocess.Popen)
    if hasattr(subprocess, "_fork_exec"):
        monkeypatch.setattr(subprocess, "_fork_exec", subprocess._fork_exec)
    try:
        with pytest.raises(RuntimeError, match="no version of rdflib-turbo==0.1.0a2"):
            gate.verify(consumer)
        assert state["reads"] == 1
        state["published"] = True
        gate.verify(consumer)
        assert state["reads"] >= 2
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_locked_provider_is_an_explicit_registry_resolution_input(tmp_path, monkeypatch):
    gate = load_gate()
    artifact = wheel(tmp_path, "rdflib-turbo>=0.2.0a7,<0.3")
    commands = fake_uv(monkeypatch, gate, '{ registry = "https://pypi.org/simple" }')
    gate.verify(artifact, provider_version="0.2.0a7")
    add = next(command for command, _ in commands if "add" in command)
    assert "rdflib-turbo==0.2.0a7" in add
    assert str(artifact.resolve()) in add


def test_real_resolver_keeps_locked_provider_when_a_newer_release_exists(tmp_path, monkeypatch):
    import hashlib
    import threading
    from functools import partial
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

    gate = load_gate()
    for name, version, dependency in (
        ("rdflib_turbo", "0.1.0a2", ""),
        ("rdflib_turbo", "0.1.0a3", ""),
        (
            "pyshacl_turbo",
            "0.1.0a2",
            'Requires-Dist: rdflib-turbo>=0.1.0a2,<0.2; extra == "test"\n',
        ),
    ):
        artifact = tmp_path / f"{name}-{version}-py3-none-any.whl"
        info = f"{name}-{version}.dist-info"
        with zipfile.ZipFile(artifact, "w") as archive:
            archive.writestr(
                f"{info}/METADATA",
                f"Metadata-Version: 2.4\nName: {name}\nVersion: {version}\nProvides-Extra: test\n{dependency}\n",
            )
            archive.writestr(
                f"{info}/WHEEL", "Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n"
            )
            archive.writestr(f"{info}/RECORD", "")
    index = tmp_path / "simple/rdflib-turbo"
    index.mkdir(parents=True)
    index.joinpath("index.html").write_text(
        "".join(
            f'<a href="../../{path.name}#sha256={hashlib.sha256(path.read_bytes()).hexdigest()}">{path.name}</a>'
            for path in sorted(tmp_path.glob("rdflib_turbo-*.whl"))
        )
    )

    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(tmp_path)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setattr(gate, "INDEX", f"http://127.0.0.1:{server.server_port}/simple/")
    # This exercises the actual uv solver and installed distribution, without
    # needing a synthetic native SHACL implementation in the fixture wheel.
    monkeypatch.setattr(
        gate,
        "PROBE",
        "from importlib.metadata import version; assert version('rdflib-turbo') == '0.1.0a2'",
    )
    monkeypatch.setattr(subprocess, "Popen", subprocess.Popen)
    if hasattr(subprocess, "_fork_exec"):
        monkeypatch.setattr(subprocess, "_fork_exec", subprocess._fork_exec)
    try:
        consumer = tmp_path / "pyshacl_turbo-0.1.0a2-py3-none-any.whl"
        gate.verify(consumer, provider_version="0.1.0a2")
        # An incompatible locked release must fail resolution, never switch to
        # the newer provider admitted by the wheel's compatible requirement.
        with pytest.raises(RuntimeError, match="No solution found"):
            gate.verify(consumer, provider_version="0.1.0a1")
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
