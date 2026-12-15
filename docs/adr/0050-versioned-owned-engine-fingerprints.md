# ADR 0050: Verify versioned owned-engine fingerprints

Status: Accepted

## Context

Compatible model requirements admit more than one SDK version. The provider's
workspace Cargo.lock selects the resolved versions and registry checksums. A
source identity that hashes only the minimum requirements does not bind that
selection. The owned native engine therefore exposes fingerprint format 2.

## Decision

Derive the declared fingerprint format from the original revision.rs bytes.
Format 2 starts with byte 2, the bytes `owned-workspace-lock`, a zero byte,
normalized provider-workspace Cargo.lock bytes and a zero byte. Continue with
the existing engine manifest, complete source inventory and all seven semantic
fork identities and features. Preserve the existing CRLF normalization.

Published archives without a format marker use the established format-1
framing and independent vectors. An unknown, malformed or ambiguous marker is
a hard error. Do not guess another identity, omit the lock, retry a different
source or relax the full archive and installed-payload checks.

The provider's Rust implementation, its independent comparison verifier and
this published-source verifier must agree on the same original source inputs.
Tests require a resolved SDK lock change to change identity, preserve CRLF
normalization and reject unknown formats. Candidate execution cohorts select
the supporting verifier by immutable source revision before native publication.
