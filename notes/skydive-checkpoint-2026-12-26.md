# 4D chair research — 26 December 2026 checkpoint

**Evidence freeze: 11:20 Athens (09:20 UTC).** This checkpoint consolidates completed, independently replayed computational work from the parallel Skydive/Codex sessions and separates it from evolving proof drafts. It does not claim independent external peer review, Lean certification, literature novelty, or a physical 4D monotile. Older notebook experiments are historical milestones, not the current frontier. No additional candidate scan was launched for this checkpoint.

## What changed

We began by reproducing Kamenetsky's 3D Chair44-style certificate, then studied why the canonical 4D assignment fails. The original project progressed from local odd-offset witnesses, to cyclic-family exclusions, to guarded algebraic prerequisites. Parallel work then made two qualitatively different advances:

1. Exact sufficient obstructions now exclude a large fraction of a precisely defined labelled 4D table space. This is classification of a finite model, not an estimate of distance to a theorem.
2. Concrete 4D marked tables now pass the finite coarsening, facet and recognizability tests. There is also a written argument from these checks to global, strongly aperiodic marked lattice tilings. That argument is the priority for external/formal verification.

## Model (not arbitrary Euclidean tiles)

Fix the 15-cell chair U = {0,1}^4 minus {1111}. A marked pose acts as x -> Gx+t with an integer translation and a fully distinguished signed-permutation frame. The 16-child dyadic dissection fixes the translated central child (I,1111) and uses (D_v P_v,4v) for each of the 15 outer binary words v != 1111. Here D_v flips the coordinates selected by v; P_v ranges over the 12 unsigned permutations of parity |v|, so every child frame is proper. No quotient by marking or coordinate symmetries is taken. There are exactly 12^15 = 15,407,021,574,586,368 labelled tables. The effective proper rotation group has 192 elements; the all-signed audit may also enumerate improper frames as a completeness check. Panels mean unit 3-facets with disjoint interiors; mere edge or vertex contact is not a matching constraint.

P0 is the least substitution contact language. Given Q, Sigma(Q) comprises genuine disjoint doubled-chair touching poses all of whose cross-child panel contacts lie in Q. C1 requires an offset-free inverse-closed language P* containing P0, with Sigma(P*) = 2P* as sets (scale translation only). An admitted odd parent translation contradicts integer registration after halving. C2 checks that complete oriented panel triples enforce exactly P*. C3 checks live-enclosure unique compatible parent (U) and universal presence of the full marked children with any compatible central enclosure (Pr). A candidate without an observed offset is not a C1 pass; a C1 pass is not a C3 pass.

## Stable finite results

| Scope | Exact outcome | Interpretation |
|---|---:|---|
| Original independent opposite-singleton family | 1,990,656 / 1,990,656 fail C1 | Complete restricted exclusion, supersedes earlier pilot counts |
| All four singleton frames free, retaining cyclic higher-weight orbits and two outer-zero choices | 23,887,872 / 23,887,872 fail C1 | Contains the preceding family; 21,897,216 additional labels within this extension |
| Whole labelled domain, weighted independent obstruction audit | 15,132,951,085,710,972 excluded / 15,407,021,574,586,368 (98.2211325690%) | Exactly 274,070,488,875,396 escape this sufficient test; not necessarily C1 passes |
| Separate outer-zero identity, common singleton transposition slice | 528 C1 passes / 371,504,185,344 | Exact residual join; separate U/Pr verification across 22 coordinate representatives reported |
| Separate order-three outer-zero prefix orbit | 216 C1 passes / 1,486,016,741,376 | 25 further offset failures per representative prefix; zero unresolved in this slice; C2/C3 not asserted for those passes |

The whole-root 86.3859953704% count is subsumed by the 98.2211325690% weighted count. Do not add these percentages, the restricted-family exclusions, or any separate slices without a disjointness/overlap audit. The order-three slice is disjoint from the outer-zero identity slice by its specified origin order; the figures above are intentionally presented separately. The complete whole-domain C1 count remains provisional. The bare chair admits periodic tilings; C1 exclusions say only that the specified marked-table certificate approach fails.

## Positive candidates (finite evidence)

| Candidate | Exact aligned C1 language | C2 oriented panel triples | C3 independently replayed finite check |
|---|---|---|---|
| B (563) | 101 -> 550 -> 563, stable, no offsets | 3,604; exactly 563 licensed poses | 988,262 first enclosures: 86,408 live, 901,854 dead; 243,016 compatible central pairs; U/Pr pass |
| F (129) | 80 -> 129, stable, no offsets | 826; exactly 129 licensed poses | 37,864 first enclosures: 2,810 live, 35,054 dead; 9,016 compatible central pairs; U/Pr pass |
| 1032 control | 112 -> 488 -> 745, stable, no offsets | 3,692; exactly 745 licensed poses | Fails U: a legal 83-pose witness blocks all 16 compatible parent options |

The 1032 control matters: even exact C1 and C2 do not imply C3. The registered verifier builds both positive certificates and the independent geometric controls. It checks ordered relative frames, actual occupied cells, exhaustive finite domains and replayable witnesses. Its implementations share the explicitly stated chair model and input tables; separate programs are not independent mathematical axiom systems. The saved clean rebuild log is evidence from the integration session, not a new replay by the author of this checkpoint.

## Global argument under review

The separate global proof package and integration proof draft give a proposed computer-assisted theorem for B and F, conditional on the finite premises and the marked model. The proof uses:

- alternating central/identity outer-zero embeddings to produce nested patches that cover all of R^4;
- U to identify a unique parent, a local argument that the parent's central child really occurs, and Pr to force every sibling;
- a connected parent adjacency graph and C1 to obtain a common anchor residue modulo 2; subtract this residue before halving, rather than assuming absolute even anchors;
- iteration to a unique hierarchy at every scale. Any translation period must lie in every 2^k Z^4, hence is zero. Full frame markings and proper rotations then bound the marked symmetry group; the written argument sharpens its order to a divisor of 16.

This is a mathematical argument for existence, recognizability and strong aperiodicity of the **marked, registered** model. Internal independent review and boundary controls have been reported. It has not yet been subjected to external specialist review or formal proof-assistant verification. Do not describe the 4D physical monotile problem as solved.

## Remaining obligations and priorities

1. **Independent global proof audit:** review C1/C2/C3 implication quantifiers, central presence, exhaustion, the common phase, arbitrary tilings and the marked symmetry argument. Reproduce the pinned positive packages. Check formalization in Lean, including actual input certificate links to the theorem; a proof of only an abstract implication does not validate the candidate data.
2. **Novelty check:** compare the exact result and model against the pinned source and latest relevant literature. No priority claim before this.
3. **Physical/geometric realization:** construct a single geometric shape that enforces the oriented panel relation without an external marking or lattice assumption. Prove matching surface compatibility, exclusion of unintended contacts and sliding, and registration for arbitrary Euclidean tilings. This is a separate, harder goal; physical manufacture of a 4D object is not required.
4. **Full classification:** the unclassified weighted remainder is not a list of actual tilings. Sessions are still working on overlap, exact census and adversarial controls. Keep the final count separate from the positive theorem. More rejected labels are not a prerequisite for proving the positive candidate theorem.

For the bare chair, the map f: Z^4 -> Z/15Z, f(x)=x0+2x1+4x2+8x3 mod 15, maps U bijectively to residues; translates by ker(f) tile the lattice periodically. Neither a negative table search nor a marked positive result changes this fact.

## Frozen artifacts and reproduction

All artifacts are preserved in [the checkpoint evidence directory](../evidence/skydive-checkpoint-2026-12-26/). Check all copied archive digests first:

```sh
cd evidence/skydive-checkpoint-2026-12-26
shasum -a 256 -c SHA256SUMS
```

Extract each archive into its own fresh directory; use the README inside it. The listed commands are from the independently replayable releases, not commands run for this checkpoint.

| Archive | Reproduction entry point in extracted root |
|---|---|
| [chair-registered-v1.zip](../evidence/skydive-checkpoint-2026-12-26/chair-registered-v1.zip) | `python3 -B verify.py` (C++20 compiler); complete B/F finite verifier and 3D/canonical-4D/1032 controls |
| [chair-c1-independent-v1.0.0.zip](../evidence/skydive-checkpoint-2026-12-26/chair-c1-independent-v1.0.0.zip) | `python3 -B certificates/replay.py; sh replay.sh quick`; use `sh replay.sh all` for full independent geometry/count rebuild |
| [A-free-singletons-replay.zip](../evidence/skydive-checkpoint-2026-12-26/A-free-singletons-replay.zip) | `python3.12 -B check.py`; individual proof: `python3.12 -B trace.py 1079468 \| python3.12 -B patch.py -`; full rebuild described in README |
| [c1-slice-126193-v1.tar.gz](../evidence/skydive-checkpoint-2026-12-26/c1-slice-126193-v1.tar.gz) | `bash replay.sh slice`, `bash replay.sh proofs`; separate prefix-orbit count and literal signed checks |
| [chair-global-proof.zip](../evidence/skydive-checkpoint-2026-12-26/chair-global-proof.zip) | `python3 -B replay.py`; B global proof, finite premises, seam/phase/fault controls |

Also retained: [registered clean rebuild log](../evidence/skydive-checkpoint-2026-12-26/registered-clean-rebuild.log), [B global argument draft](../evidence/skydive-checkpoint-2026-12-26/B-global-proof-draft.md) and [integration logic draft](../evidence/skydive-checkpoint-2026-12-26/integration-logic-draft.md). The draft snapshots retain their original relative source links, which refer to the original working folders; use the portable archives for a self-contained replay.

Pinned upstream: [Monotile-RN at b174f72](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f), [Kamenetsky's preprint](https://arxiv.org/abs/2610.00916v1). This snapshot checks file integrity and reconciles the recorded counts; it does not rerun lengthy computations or claim a new proof.
