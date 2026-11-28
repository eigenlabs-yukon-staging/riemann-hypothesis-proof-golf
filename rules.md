# Riemann Hypothesis Proof Golf — 5% minimum improvement

## Dev status

This is a Yukon dev deployment using the existing Riemann demo's placeholder
baseline. No real RH proof, protected theorem, Lean toolchain or library commit
has been verified. The 357-byte fixture is not an RH proof and is not an accepted
mathematical result. Numeric scoring is disabled by the protected baseline gate
until a real baseline is pinned and independently verified. The bootstrap entry
may be retained as an unscored fixture acknowledgment only.

## Goal and size rule

Reduce the source size of a proof of the exact protected Riemann hypothesis
theorem without weakening its statement, altering protected definitions, adding
axioms, using sorry/admit, or modifying the verifier.

An improvement counts only if the proof is valid AND

`100 * candidate_bytes <= 95 * last_accepted_bytes`.

Exactly 5% qualifies. Compare with the last accepted proof, not the initial
baseline or a participant's claimed reference. Reject smaller cuts and keep the
incumbent unchanged. Integer arithmetic determines the cutoff:
`floor(95 * last_accepted_bytes / 100)`.

## Deterministic byte count

The pinned verifier counts UTF-8 bytes in every file under submission/ except
submission.json. Include all proof source, helper code, and proof exposition.
The manifest is metadata only: putting proof arguments or helper code there to
evade counting invalidates the submission. No source compression, external
unsubmitted helper dependencies, or name/encoding tricks may hide proof size.
The same count applies to the baseline and every incumbent.

Use claim 0 with an exact integer score and its source-file evidence. The protected
`score_source: {claim: 0, count: bytes}` binding checks this declaration against
the actual immutable file snapshot. The protected objective maximum is the
incumbent's integer 5% cutoff; a larger numeric claim fails intake even if the
participant supplies a false smaller checker input.

Declare the `five_percent` check with `candidate_bytes` equal to that count.
The check reads the organizer-owned checkpoint, never a participant's incumbent.
It must pass before any numeric score is emitted. It also requires a verified
real baseline; that flag is false in this deployment.

## Proof verification and promotion

Hosted evaluation uses the pinned llm-verifier workflow and gpt-6-astra review.
An LLM review is not a Lean kernel certificate. Real acceptance additionally
requires an independent pinned Lean rebuild, exact theorem/definition comparison,
and an axiom dependency report no stronger than the allowed baseline.

Promotion is manual. Before accepting a candidate, the organizer must compare its
independently measured bytes against the latest accepted proof using the integer
gate and reject stale checkpoint results. Serialize acceptance decisions. After
each acceptance, update the protected checkpoint and objective maximum together
through the challenge files API, reconcile the scoring revision, and only then
review another candidate. A hosted score from an older checkpoint alone cannot
authorize acceptance. Submissions below the cutoff are necessary, not sufficient.

The native Yukon minScoreImprovementBips field is scalar-only; this challenge
uses a Pareto verifier, a protected cutoff, and manual promotion instead.

## Bootstrap and launch requirements

The only allowed unscored bootstrap claim is that the supplied text is a dev
placeholder and establishes no RH proof. Do not assign it a mathematical score.
Other partial arguments or sub-5% cuts are not accepted improvements.

To enable real scoring, the organizer must pin the accessible baseline repository
and full commit, exact protected theorem and definitions, Lean and library
versions, allowed axioms, independent verification evidence, and measured source
bytes. Replace the placeholder, update the checkpoint and cutoff atomically, and
reconcile. No arbitrary declared byte count or true flag is verification evidence.
