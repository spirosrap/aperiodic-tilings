# Research question and next steps

## Target
Kamenetsky's specific finite question: with the central child translated and 15 outer children chosen homochirally, does a full-frame marking of C4 exist with exact coarsening closure C1? If found, test facet tightness C2 and the two-shell unique-parent and presence checks C3. A physical unmarked polyhedral construction needs further proof of geometric realization and lattice registration.

## Completed
1. Visual Hat primer, exact coordinates and introductory proofs.
2. Visual chair primer, derivation of the rep-tile and frames.
3. Re-executed the 3D certificate (0.8s, no propagation shortcut or search cutoff).
4. Re-executed the 4D canonical failure (16.28s, 39,972 offsets).
5. Extracted and directly checked an explicit offset witness using exact integer cells and all 256 child-pair checks.

6. Traced the canonical offset through two closure expansions and a level-3 seed; counted a [face-local rejection family](face-obstruction.md) of 3,869,835,264 full assignments.

7. Generalized the [central-inversion obstruction](central-inversion-filter.md) to any qualifying axis and any allowed seed contacts; rejected all 1,000 uniformly sampled assignments using small substitution patches.

8. Restricted eight-diagonal coarsening closure eliminated [152 of 200 cyclic-family hard cases](diagonal-closure-filter.md), independently replayed all short certificates; 48 remain inconclusive.

9. Found shared cyclic orientation structure and [eliminated all 48 hard cases](cyclic-closure-filter.md), completing the finite cyclic-symmetry benchmark with short certificates.

10. Relaxed the upstream identity restriction on the zero-index outer child to the only other cyclic-invariant even permutation. [Both complete fixed-center cyclic-invariant branches](complete-cyclic-invariant-family.md) now fail C1: 13,824 distinct tables, including 196 additional short hard-case certificates.

11. [Independent audit](independent-cyclic-audit.md): all 13,824 tables independently enumerated and checked with separate geometry/arithmetic; all 396 hard chains replayed. Exact strict singleton-orbit relaxation pilot: 4,100 of 4,356 rejected; 256 inconclusive.

12. All 256 pilot survivors fail the diagonal filter. [Full strict singleton-orbit relaxation](full-singleton-relaxation.md) separately enumerated all 152,064 tables; 151,808 inversion-rejected and exactly the 256 pilot hard cases diagonal-rejected. No inconclusive tables in this defined family.

## Candidate next work (not yet performed)
0. Define a genuinely new relaxation, for example another cyclic orbit split or more than one independent defect, and measure exact necessary constraints. The single singleton-orbit defect family is complete; do not repeat it.
1. Encode necessary survival constraints from the central-inversion obstruction in SAT/SMT. Every axis must lack at least one required contact, even at level two. Solve that residual constraint problem, then test surviving candidates against full closure.
2. Test restrictions to coordinate slices and conjugation-invariant subfamilies; compare the published D4, Z2×Z2, Z4, and 3D lift failures. Do not assume a slice inherits the entire marked rule without proof.
3. If a necessary condition is correct, encode it in a constraint solver or branch-and-bound search; validate pruning on the complete 3D small search first. Record scope, completeness, and resource costs.
4. Only test C2 and C3 after a candidate passes C1 exactly. If no candidate survives a bounded family, label the family and proof or search limits; no universal impossibility claim.

## Literature / novelty
- [Hat](https://arxiv.org/abs/2303.10798), [Spectre](https://arxiv.org/abs/2305.17743).
- [Tsiokos, Chair44](https://arxiv.org/abs/2609.19214) and [Kamenetsky](https://arxiv.org/abs/2610.00916).
- [Goodman-Strauss odd prime dimensions](https://arxiv.org/abs/2612.27578): separate constructions, not 4D.
- [JACKIE / all-dimensions source and mechanical report](https://github.com/jconorgrogan/palomar-chair-verification): author-reported successful Lean compilation; reported independent preflight budget exhausted before final statement comparison / external kernel verification. The strong full-symmetry claim is separate. This notebook does not audit JACKIE; a proposed physical 4D tile is not a solution to the specific frame-marked chair question.

Study source statements precisely before claiming novelty. C1-failure data are local obstructions, not proof that a local patch extends globally.
