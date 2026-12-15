"""Provider identity cannot use an external or incomplete engine source."""

import importlib.util
from pathlib import Path

import pytest


def module():
    spec = importlib.util.spec_from_file_location(
        "provider_identity", Path(__file__).resolve().parents[1] / "scripts/provider_identity.py"
    )
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


@pytest.mark.parametrize(
    "source,path", [("git+https://example.invalid/x", "crates/engine"), (None, "outside")]
)
def test_metadata_cannot_substitute_external_engine_authority(tmp_path, source, path):
    metadata = {
        "resolve": {"nodes": []},
        "packages": [
            {
                "name": "pyshacl-turbo-engine",
                "source": source,
                "manifest_path": str(tmp_path / path / "Cargo.toml"),
            }
        ],
    }
    with pytest.raises(ValueError, match="archive-owned local SHACL engine"):
        module().derive(tmp_path, metadata)


def test_fingerprint_inventory_must_include_every_owned_implementation(tmp_path):
    root = tmp_path / "crates/engine"
    (root / "src").mkdir(parents=True)
    (root / "Cargo.toml").write_text('[package]\nname="pyshacl-turbo-engine"\n')
    (root / "src/revision.rs").write_text('include_bytes!("revision.rs");\nfn update_source() {}\n')
    (root / "src/omitted.rs").write_text("// executable implementation\n")
    metadata = {
        "resolve": {"nodes": []},
        "packages": [
            {
                "name": "pyshacl-turbo-engine",
                "source": None,
                "manifest_path": str(root / "Cargo.toml"),
            }
        ],
    }
    with pytest.raises(ValueError, match="complete engine implementation"):
        module().derive(tmp_path, metadata)


def test_matcher_is_a_mandatory_semantic_fork_and_its_bytes_change_identity(tmp_path):
    helper = module()
    assert "fancy-regex" in helper.FORKS
    (tmp_path / "vendor").mkdir()
    (tmp_path / "vendor/turbo-source-identity.rs").write_text("// shared identity\n")
    fork = tmp_path / "vendor/fancy-regex-0.19.2"
    (fork / "src").mkdir(parents=True)
    (fork / "Cargo.toml").write_text('[package]\nname="fancy-regex"\n')
    (fork / "build.rs").write_text("fn main() {}\n")
    source = fork / "src/vm.rs"
    source.write_text("// original matcher implementation\n")
    package = {"name": "fancy-regex", "manifest_path": str(fork / "Cargo.toml"), "source": None}
    baseline = helper.fork_identity(tmp_path, package, ["python-re", "std"])
    source.write_text("// changed matcher implementation\n")
    assert helper.fork_identity(tmp_path, package, ["python-re", "std"]) != baseline
    source.write_text("// original matcher implementation\n")
    assert helper.fork_identity(tmp_path, package, ["std", "python-re"]) == baseline
    assert helper.fork_identity(tmp_path, package, ["std"]) != baseline


@pytest.fixture
def sdk_identity_source(tmp_path):
    helper = module()
    root = tmp_path / "crates/engine"
    (root / "src").mkdir(parents=True)
    (root / "Cargo.toml").write_text('[package]\nname="pyshacl-turbo-engine"\n')
    (root / "src/revision.rs").write_text(
        'pub const FINGERPRINT_FORMAT: u8 = 2;\ninclude_bytes!("revision.rs");\nfn update_source() {}\n'
    )
    packages = [
        {
            "id": "engine",
            "name": "pyshacl-turbo-engine",
            "source": None,
            "manifest_path": str(root / "Cargo.toml"),
        }
    ]
    nodes = [{"id": "engine", "features": []}]
    (tmp_path / "vendor").mkdir()
    (tmp_path / "vendor/turbo-source-identity.rs").write_text("// shared\n")
    for name in helper.FORKS:
        fork = tmp_path / "vendor" / name
        (fork / "src").mkdir(parents=True)
        (fork / "Cargo.toml").write_text(f'[package]\nname="{name}"\n')
        (fork / "build.rs").write_text("fn main() {}\n")
        (fork / "src/lib.rs").write_text("// semantic fork\n")
        packages.append(
            {"id": name, "name": name, "source": None, "manifest_path": str(fork / "Cargo.toml")}
        )
        nodes.append({"id": name, "features": []})
    return tmp_path, {"packages": packages, "resolve": {"nodes": nodes}}


def test_sdk_lock_versions_change_format_two_identity(sdk_identity_source):
    root, metadata = sdk_identity_source
    lock = root / "Cargo.lock"
    lock.write_text("version=4\n# sdk 6.5.20\n")
    helper = module()
    original = helper.derive(root, metadata)
    lock.write_text("version=4\n# sdk 6.5.21\n")
    assert helper.derive(root, metadata)["engine_fingerprint"] != original["engine_fingerprint"]
    lock.write_bytes(b"version=4\r\n# sdk 6.5.20\r\n")
    assert helper.derive(root, metadata) == original


def test_unknown_sdk_identity_format_is_rejected(sdk_identity_source):
    root, metadata = sdk_identity_source
    revision = root / "crates/engine/src/revision.rs"
    revision.write_text(revision.read_text().replace("u8 = 2", "u8 = 3"))
    with pytest.raises(ValueError, match="fingerprint format"):
        module().derive(root, metadata)
