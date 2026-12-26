# Aperiodic tilings: from the Hat to higher-dimensional chairs

An exploratory research notebook by Spiros Raptis. The goal is to understand the mathematical mechanism of aperiodic monotiles, reproduce published finite certificates, and explore the specific open frame-marking problem for the four-dimensional chair. **ARIADNE (F129) is now a Lean-checked aperiodicity theorem for a marked, lattice-registered four-dimensional chair.** No unmarked geometric monotile, unrestricted Euclidean realization, or priority claim is made.

## ARIADNE (F129) · marked registered aperiodicity theorem

The Lean kernel accepted `F129.Geometry.F129_marked_aperiodic`: a legal infinite F129 tiling exists, and every legal tiling in the marked registered model has only the zero translational period. The theorem depends only on `propext`, `Classical.choice`, and `Quot.sound`, with no additional axioms. The proof includes exact C1 in both directions, local U and Pr, a unique actual complete-parent partition, a common phase, legal coarsening and an explicit nested-patch construction of existence. **The 735-module source-only rebuild has passed.**

[Theorem, assumptions, proof structure and reproducibility](lean/F129/FINAL-THEOREM.md) · [Illustrated ARIADNE guide](https://spirosrap.github.io/aperiodic-tilings/f129.html) · [Complete Lean sources (archive)](lean/F129/evidence/f129-final-source.tar.gz) · [Replay result](lean/F129/evidence/clean-replay-result.json).

ARIADNE names the marked model, not a proved geometric monotile. The bare chair admits periodic tilings; a surface-key construction that forces the allowed marked contacts and registration in arbitrary Euclidean tilings remains open. This builds on Kamenetsky's [frame-marking framework](https://arxiv.org/abs/2610.00916), without claiming priority or peer review.

## ARIADNE geometry phase paused · 27 December 2026

**Concrete obstruction, not a retraction.** Independent complementary panel keys force additional contacts; an explicit 240-cell periodic quotient satisfies the relaxed language but violates original F129. A stronger exact vertex-star row-span calculation also excludes small (half-unit) polyhedral deformations preserving the fixed F129 placement hierarchy. The marked Lean theorem remains valid; unrestricted geometric realization remains open. We are pausing this design route rather than repeatedly testing similar reliefs. [Proof scope, reproducible algorithms and evidence](notes/ariadne-geometric-obstruction.md).

**Next direction:** independent targeted Lean replay of the separate [JACKIE construction](https://github.com/jconorgrogan/palomar-chair-verification) at its pinned public proof revision, followed by geometry-first exploration if warranted. The author reports a successful Lean build with the former C premise discharged; full external verification timed out. Our replay is in progress, not a new result or a priority claim.

## Earlier computational checkpoint · 26 December, 15:38 Athens

[Completed computational checkpoint and reproducible evidence](notes/skydive-final-2026-12-26.md). Within the fixed 12^15 labelled, marked lattice model, the original and independent C1 computations agree: **638,276,952 exact C1 passes; 15,407,020,936,309,416 failures; zero unclassified.** Three specific marked tables (B563, F129, F322) have separately replayed finite C1–C3 certificates. The written global argument and broader C3 reduction await independent review; geometric realization remains open. An additional expensive direct B563 shell test was intentionally stopped, not inferred complete. [Replay packages and checksums](evidence/skydive-final-2026-12-26/). [Earlier 11:20 freeze](notes/skydive-checkpoint-2026-12-26.md) and the historical entries below record the path to the current result, not current unclassified counts.

## F129 global-bridge audit · 26 December, evening

[Illustrated guide: From the Hat to F129](https://spirosrap.github.io/aperiodic-tilings/f129.html). A fresh F129-only replay and a separate direct doubled-cell-centre checker matched all 37,864 first covers with one compatible parent each and all 9,016 compatible centre pairs, including 144,256 child-presence checks. The simplified F129 proof uses these universal local properties and exact C1, not global extendibility of every local cover. [Technical proof and reproduction](notes/f129-global-bridge-audit.md) · [Evidence](evidence/f129-global-bridge-2026-12-26/). At that checkpoint the argument was conditional on the finite premises; the concrete Lean proof above now discharges those premises for the marked registered model. Physical realization remains open. No new broad scan or priority claim.

## Start here
- [Research notebook website](https://spirosrap.github.io/aperiodic-tilings/)
- [Interactive Hat mathematics primer](https://spirosrap.github.io/aperiodic-tilings/hat.html)
- [Chair tiling mathematics and Q&A](https://spirosrap.github.io/aperiodic-tilings/chair.html)
- [Six-page visual chair guide (PDF)](docs/chair-tilings.pdf)
- [Questions and conceptual notes](notes/questions.md)
- [Research scope and next experiments](notes/research-plan.md)

## Reproduced on 25 December 2026

Pinned upstream: [D. Kamenetsky, Monotile-RN](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f), [paper arXiv:2610.00916](https://arxiv.org/abs/2610.00916).

| Check | 3D marked chair | 4D canonical assignment |
|---|---|---|
| Coarsening closure | 30 → 44 → 44 (exact) | 46 → 158 → 3,354 → 39,972 offsets |
| Facet tightness | 135 triples; 44 of 2,388 poses | Not reached |
| Enclosure analysis | 33 total; 15 live; unique parent in all 15 | Not reached |
| Search limits | 0 | Not applicable |
| Mac M4 runtime | 0.80 s, propagation disabled | 16.28 s |
| Outcome | CERTIFIED=True | C1 fails for this assignment |

A concrete offset witness is recorded: two 16-child supertiles, relative frame −I₄ and translation (0,1,1,1), have disjoint cells and exactly one permitted contacting child pair under the expanded language. Halving the translation gives (0,½,½,½), breaking lattice registration. See [witness data](evidence/4d-offset-witness.json). This is not a counterexample to the general 4D existence problem.

### Reproduce
Requires Python 3 and Git. No numerical packages needed.
```bash
bash experiments/reproduce.sh
```
The script clones the pinned upstream, runs the exact 3D certificate without the propagation shortcut, then the canonical 4D closure and witness. It saves new logs in .work; the committed [evidence](evidence/) is from the initial replay. The computation corroborates the published marked, lattice-registered certificate, not an independent proof of every claim in the paper.

## First pruning experiment

A face-local witness scheme excludes **3,869,835,264** assignments from C1, by counting 108 eight-frame skeletons with seven unconstrained children. This is only ~0.0000251% of the full search space. See [derivation and scope](notes/face-obstruction.md), [script](experiments/face_obstruction.py), and [log](evidence/face-obstruction.log). No literature novelty claimed.

## General central-inversion filter

A single qualifying axis is enough to force an offset by the same three-step proof, without requiring all eight face contacts to be one inverse pair. On 1,000 uniformly sampled assignments, 988 were rejected from two-level patches and 12 more from three-level patches, taking about 10.7 seconds including regression checks. This is strong empirical coverage, not an exhaustive percentage. Exhaustively across the specified cyclic Z4 family, 6,712 of 6,912 were rejected; 200 were inconclusive. The D4 and Klein-four families were fully rejected. See [proof and filter](notes/central-inversion-filter.md) and [script](experiments/central_inversion_filter.py).

## Hard-case benchmark: restricted diagonal closure

The next sufficient constraint eliminated **152 of the 200** cyclic-family survivors, with every rejection verified by a 4–15-step exact contact certificate. Combined rejection: **6,864/6,912 (99.3056%)**, leaving 48 inconclusive. See [proof and reproduction](notes/diagonal-closure-filter.md).

## Final cyclic-family benchmark

The 48 remaining assignments all have singleton child frames with a common 4-cycle or its inverse. Enlarge the restricted parent-frame group to the 32 proper signed cyclic rotations: **all 48 eliminated**, independently replayed explicit 4–13-step offset certificates. Thus all 6,912 in the specified cyclic family are now covered by sufficient rejection filters; this reproduces the previously reported negative family result, not universal nonexistence. See [derivation and evidence](notes/cyclic-closure-filter.md).

## Complete cyclic-invariant fixed-center family

The upstream enumerator fixes the zero-index outer child to identity, in addition to the translated central child. Relaxing the outer restriction permits its half-turn as well under cyclic invariance. The second 6,912-table branch was fully rejected, including 196 short hard-case certificates. Hence **13,824/13,824** fixed-center homochiral cyclic-invariant assignments fail C1. [Exact scope and reproduction](notes/complete-cyclic-invariant-family.md).

## Independent audit (26 December 2026)

[Read the full audit, exact model, allowed motions, completeness proof, controls and next test](notes/independent-cyclic-audit.md). A new checker with its own integer-cell geometry and signed-axis arithmetic independently enumerated all 13,824 tables, validated 13,428 inversion witnesses and replayed all 396 stored hard-case certificates; every count matched. A strict one-singleton-orbit relaxation around the 396 hard cyclic bases was then exhaustively piloted: 4,100 of 4,356 rejected, **256 inconclusive**, not tilings. See [audit evidence](evidence/independent-audit/).

## Bounded-relaxation closure pilot

All 256 previously inconclusive inversion survivors in the 4,356-table pilot fail the diagonal closure. The same witnesses also reject under the signed-cyclic superset. All chains independently replayed; all 86,652 signed-cyclic parent templates audited by direct geometry. Thus every table in the targeted pilot fails C1, not yet every table in the full 152,064-table relaxation. [Exact scope, proof and evidence](notes/relaxed-pilot-closure.md).

## Complete strict singleton-orbit relaxation

All **152,064/152,064** tables rejected: 151,808 by inversion, 256 by diagonal closure. The 256 match exactly the earlier pilot hard cases; none are inconclusive. Every case has a compressed, replayable odd-offset certificate. [Exhaustive definition, stage counts, proof and audit artifacts](notes/full-singleton-relaxation.md). The full 4D space remains open.

## Exact C1 implication and expanded representative witness

[Quantified C1/least-fixed-point definitions, one-sided soundness lemma, and complete eight-step trace of table 134419](notes/c1-rejection-implication.md). All 20 initial contacts used by this witness are explicitly located in a finite level-two substitution patch, including their coordinates and rotations; the trace lists every cross-child pair and terminal odd offset. No new search was run.

## Independent opposite singleton relaxation (bounded pilot)

Free the frames at $e_0$ and $e_2$ independently, retaining the other constraints: **1,990,656** raw labelled tables, containing both earlier excluded families. A deterministic pilot of 576 tables across two bases and both branches rejected 568 by level-two inversion and eight by diagonal closure. Of these, 528 were genuinely new off-half-turn tables; all negative witnesses independently replayed using explicit finite substitution patches. Zero tested inconclusive; no full scan or family-wide extrapolation. [Exact variables, count, constraints, controls and artifacts](notes/independent-singletons-pilot.md).

## Phase handoff

[Reproducible research handoff (26 December 2026)](notes/phase-handoff.md): exact model, disjoint family accounting, controls, shared checker dependencies, proof obligations from C1 through physical realization, and one proposed bounded next test. **1,824,240 tables remain untested**, with no C1-passing 4D table or new tiling established. No additional scan was run for this handoff.

## Four additional hard bases (bounded pilot)

The preselected bases 96, 104, 108 and 116 in both branches gave **1,152** independently replayed exclusions (1,056 new off-half-turn tables, 96 earlier controls). No restricted survivor or C1 pass. All eight blocks have the same four inversion survivors; their diagonal proofs share a four-child odd-offset obstruction. [Selection, proof structure, exact counts, controls and replayable artifacts](notes/four-hard-bases-pilot.md). The remaining **1,823,184** tables are untested across these studies; the batch stops here.

## Four-contact guarded prerequisite proof

On a precisely specified **384-table fiber**, a uniform two-round schedule of 19 aligned parents forces the terminal four-contact contradiction from level-three seeds. Finite guards were exhaustively checked and independently reconstructed, including the closed-boundary and half-integer controls. This adds 176 new conditional C1 exclusions; 1,823,008 tables remain untested across the larger family. [Exact fiber, proof, controls and evidence](notes/four-contact-guard-fiber.md). No broader scan or tiling theorem.

## Coordinate-conjugation transport

The exact whole-family coordinate stabilizer is the four-element subgroup preserving the two singleton pairs. Its reflection transports the proved 384-table fiber to a disjoint 384-table fiber, producing 188 additional conditional C1 exclusions by symmetry (not a new scan). [Transport lemma, exact subgroup, independent positive and broken controls, IDs and reproducibility](notes/coordinate-conjugation-transport.md). Cumulative: 167,836 excluded, 1,822,820 unclassified. No C1 pass or tiling result.

## Twelve-state double-sign prerequisite criterion

A proved sufficient zero-translation seed condition on twelve ordered axis states recovers the four-contact obstruction via 4 → 2 → 1 parents. All 768 saved source/reflected tables satisfy it; selected proofs use 9–13 aligned steps, versus 19. An explicit reduced valid seed set separates the compact condition from the old guard; a broken required seed is also checked. [Geometry, quantifiers, finite controls and reproduction](notes/twelve-state-prerequisite.md). No new tables tested; cumulative counts unchanged.

## Address-level seed proof on a one-variable fiber

For a saved representative, varying only the adjacent weight-two orbit representative across its 12 even permutations gives a complete finite address certificate: 80 shared/guarded pairs cover 292 active obligations; two cases genuinely require level-three seed contacts. Independently materialized patches verify each guard, including a broken anchor equality and replacement. Ten additional conditional C1 exclusions, no closure scan. [Address equations, explicit parametric identities, exact scope and artifacts](notes/address-variation-witnesses.md).

## Algebraic classification of the saved address cover

The 80 witness records separate into 23 constant identities, 12 fixed-anchor final-factor identities, 23 fixed-anchor frame guards and 22 anchor/frame guards. The 35 uniform identities cover 234 of 292 assigned obligations. The remaining exact guards simplify to coordinate predicates, and the direct independent patch checker verifies all 960 record/slot comparisons. [Full classification, exact equations and reproducible cover](notes/address-template-classification.md). No new tables or exclusions.

## Permutation-dependent recipes for the three hard address keys

On the same twelve-choice slice, keys 6, 10 and 11 now have four coordinate-image branches each with the last digit inferred by anchor equality. All 36 obligations pass independent direct patch checks. Exact constraint searches refute an unbranched rule in the declared finite bit-vector formula grammar (depth 2 or 3), not more general constructions. [Explicit formulas, branch proof, old-cover comparison and controls](notes/three-key-address-recipes.md). No new tables or exclusions.

## Alternating-orbit dependency audit of the twelve recipes

On the bounded 12×4 parameter domain, 22 of 36 selected recipe instances are formally independent of the alternating frame. The other recipes have 38 first-premise failures across changed orbit values, but all 144 target contacts occur in L2. Every one of the 36 targets has a common alternating-support-free address witness (34 at L2, two at L3). [Exact footprints, activation proof, controls and evidence](notes/alternating-recipe-dependencies.md). Local contact result only; no additional C1 exclusions.

## Complete compact seed cover on the 12-by-4 alternating domain

All **48** tables now fail the compact C1 criterion, including **33 new deduplicated exclusions**. Recomputed activation adds 33 state instances; 488 explicit guarded witnesses cover all 1,300 oriented obligations. Independent direct patches and finite 4→2→1 replay verify every complete certificate, including a deliberately omitted new-state prerequisite. [Exact proof, control and evidence](notes/alternating-compact-cover.md). Cumulative 167,879 excluded; 1,822,777 unclassified. No generic closure or wider scan.

## Algebraic alternating guard audit

All 55 variable-frame records are classified: 41 literal final-factor cancellations, 11 fixed-anchor coset guards, and 3 matching anchor-character/coset guards. All 133 support-free variable-target records solve a unique matrix equation. Independent direct patches replay all 48 earlier negative C1 certificates, with zero new exclusions. [Algebra, controls and reproducible artifacts](notes/alternating-guard-algebra.md). No wider scan.

## Scope
The bare chair admits periodic tilings. The challenge is enforcing the dyadic hierarchy through local marks; arbitrary 3D or 4D frame assignments are not guaranteed to work. The proposed physical 4D monotile JACKIE and odd-prime-dimensional results are distinct from this exact chair-marking question.

## Attribution
Original Hat: Smith, Myers, Kaplan, Goodman-Strauss, [An aperiodic monotile](https://arxiv.org/abs/2303.10798). Original illustration CC BY 4.0; geometry from [hatviz](https://github.com/isohedral/hatviz), license retained. Chair figures: D. Kamenetsky, [arXiv:2610.00916](https://arxiv.org/abs/2610.00916), CC BY 4.0. Upstream code MIT; see licenses/. This repository links to and runs the original code rather than re-publishing it wholesale.
