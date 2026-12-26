# ARIADNE (F129): a Lean-checked marked registered aperiodicity theorem

**Result, 26 December 2026.** **ARIADNE (F129)** names the marked registered model and theorem, not a geometric monotile. The Lean kernel accepted `F129.Geometry.F129_marked_aperiodic`: at least one legal infinite F129 marked registered arrangement exists, and every such arrangement has no nonzero translational period. The final imported theorem depends only on the standard axioms `propext`, `Classical.choice`, `Quot.sound`.

The model consists of the 15-cell four-dimensional chair, 192 proper signed-permutation frames, integer anchors, an exact 16-child dyadic substitution, and the 129 listed directed registered contacts. A legal arrangement covers every unit cell (odd doubled centre representation) and all pairs are legal. No continuous-motion or unmarked shape theorem is implied. The bare chair has periodic tilings. Surface-key realization, registration, and exclusion of unintended Euclidean packings are not established. No novelty or peer-review claim is made.

## What was checked

1. Exact child dissection, proper frames, genuine contacts, forward and reverse C1 (129 forward interfaces, 8,579 reverse witnesses, 33,024 raw triples).
2. U/Pr: 18 kernel-checked unsatisfiability certificates, 6,070 root geometry certificates, exact sparse clause correspondence, 16 root roles. All nine local conditions instantiated; unique actual complete parent.
3. Complete-parent partition, common phase, exact dyadic block quotient. Every quotient is legal, and periods must halve indefinitely. Hence only the zero period is possible.
4. Existence: legal inflation and translation preserve legality, and the twice-inflated patch shifted by (-2,-2,-2,-2) contains the original root. Iterate this operation to produce nested patches covering every integer box. Their union is a legal infinite arrangement. This is constructive in the stated model; no appeal to an unproved global existence assumption.

## Reproduce

Source dependency closure: `evidence/f129-final-source.tar.gz` (735 project modules, Std alone), SHA-256 `ea35e7a69c0d62633a63d58786afb1d9b8abdd9c9f770f3591369de524da686d`. Exact Lean 4.36.0 commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The manifest inside the archive records exact sources, original compiled hashes and dependency graph. The source-only replay reruns Lean with no external SAT solver or precompiled project modules:

```sh
python3 replay_final_proof.py evidence/f129-final-source.tar.gz /tmp/f129-clean-replay --lean /path/to/lean --workers 2
```

The original theorem and import/axiom audit passed, and the fresh source-only rebuild completed all **735/735 modules** in 3381.58 seconds (56 min 22 s), using two workers, without any failures, external solver or precompiled project modules. The exact source hashes for all 735 modules were compared with the archived manifest. See [clean replay result](evidence/clean-replay-result.json), [all per-module receipts](evidence/clean-replay-progress.json), [final clean kernel output](evidence/clean-replay-final.log), and [original final theorem import audit](final-theorem-audit.log). This is an end-to-end reproducibility check, not a claim of external peer review.

## Source and evidence map

- [Existence.lean](Existence.lean): final theorem, nested growing patches, legal infinite union.
- [Concrete.lean](Concrete.lean): exact 16-child table and 129 directed contact poses. [GeometryBase.lean](GeometryBase.lean) and [RegisteredModel.lean](RegisteredModel.lean): model definitions.
- [FullC1.lean](FullC1.lean): exact forward and reverse coarsening closure; imported generated proof modules are in the source archive.
- [LocalComplete.lean](LocalComplete.lean), [UBridge.lean](UBridge.lean), [PrBridge.lean](PrBridge.lean): full actual parent recognition and finite formula correspondence. The original [SAT inputs and LRATs](upr-sat/) and [root geometry data](upr-geometry/) are separate from their checked Lean proofs.
- [ParentPartition.lean](ParentPartition.lean), [ParentPhase.lean](ParentPhase.lean), [Quotient.lean](Quotient.lean), [Period.lean](Period.lean): global partition, common phase, legal normalized quotient, infinite period halving.
- [Inflation.lean](Inflation.lean): legality of inflation and recentering.
- [All source files](evidence/f129-final-source.tar.gz): exact checked dependency closure, including generated proof modules, original source and build hashes. [SHA256SUMS](SHA256SUMS) lists public release file checksums.

The finite face-triple C2 certificate described in the earlier computational notebook is distinct from geometric realization; the Lean theorem uses the 129 directed contact catalogue itself as the exact matching relation. Arbitrary physical Euclidean contact enforcement is not proved here. Our starting point is Dmitry Kamenetsky’s [frame-marking and finite-certificate framework](https://arxiv.org/abs/2610.00916) and Ioannis Tsiokos’s [3D Chair44](https://arxiv.org/abs/2609.19214). This result concerns the stated marked model, not the stronger continuous geometric problem.
