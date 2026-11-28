# Riemann Hypothesis Proof Golf

Yukon **dev** challenge. Only independently valid proof compressions of at least
5% relative to the last accepted proof count. Exactly 5% qualifies.

**Unverified against the real repository.** The baseline is a placeholder and
numeric scoring is deliberately gated off. See [rules.md](rules.md) for the byte
metric, manual acceptance procedure, and requirements for enabling real scores.

Edit only `submission/`. The organizer-owned `checkers/checkpoint.json` and
`verifier.json` bind the current incumbent and its exact maximum candidate size.
The hosted workflow counts bytes itself; a submitted size claim is not trusted.

Run `llm-verifier check --root .` using verifier revision
`939a35dbb233c062ae514bd9abc62d3168eba1fc`. Run checker fixtures with
`llm-verifier test-checkers --root .`. Neither command proves RH.
