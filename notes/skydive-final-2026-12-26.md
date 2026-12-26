# 4D chair — completed computational checkpoint, 26 December 2026

**Scope:** AI-assisted, computer-aided research into a fixed labelled, lattice-registered model. This records the completed independent C1 census, three separately replayed finite certificates, and the limits of additional proof attempts. It supersedes the incomplete counts at the [11:20 checkpoint](skydive-checkpoint-2026-12-26.md). It is not a claim to the first geometric 4D monotile, an externally peer-reviewed theorem, or a Lean verification. No new exhaustive scan was launched to assemble this publication.

## Exact model and finite census

Use the corner-deleted four-cube of 15 closed unit cells with disjoint interiors, indexed by (V=\{0,1\}^4\setminus\{1111\}). Marked poses are proper signed-permutation rotations (192 possibilities) and integer translations. In the prescribed dyadic dissection the centre is ((I,\mathbf 1)); the fifteen outer poses are ((D_vP_v,4v)), (v\in V), where the signs of (D_v) are determined by (v), and the unsigned permutation (P_v) has parity (|v|\bmod2). Each outer position has 12 choices, **including the separate outer origin**. The centre remains fixed. Tables are labelled, not divided by a marking quotient. The universe is (12^{15}). This is not a search over all geometrical shapes or arbitrary Euclidean motions.

For the exact finite C1 predicate, form the least hierarchical contact language (P_0) from genuine substitution contacts. For a touching parent pose (p=(g,t)), all cross-child contacts form the complete requirement set (D(p)). For a language (Q), admit a parent exactly when (D(p)\subseteq Q). C1 requires an inverse-closed fixed language containing (P_0), equality of admitted doubled-parent poses and (2Q), and no parent with an odd translation component. A genuine forced odd pose refutes this condition for that table. C1 is a finite property, not necessary for all possible global tiling proofs.

The original two-shard computation was fully matched by the independent centered-coordinate census and a separate lower-corner raster replay, finished at 14:16 Athens. The final disjoint counts are:

| Labelled tables | Shard 0 | Shard 1 | Together |
|---|---:|---:|---:|
| Domain | 7,709,454,854,258,688 | 7,697,566,720,327,680 | 15,407,021,574,586,368 |
| Stage A sufficient failures | 7,709,454,447,454,608 | 7,697,566,351,440,312 | 15,407,020,798,894,920 |
| Retained after A | 406,804,080 | 368,887,368 | 775,691,448 |
| Stage B exact C1 failures | 73,882,656 | 63,531,840 | 137,414,496 |
| **Exact C1 passes** | **332,921,424** | **305,355,528** | **638,276,952** |
| Unclassified | 0 | 0 | 0 |

**Total C1 failures: 15,407,020,936,309,416.** The earlier 1,990,656-table and 23,887,872-table exclusions and weighted 98.2211% sufficient-filter benchmark overlap this census; do not add them. Only the disjoint Stage A failures, Stage B failures and positives sum to the domain. The 35,229,712 canonical-prefix residual records carry distinct-image prefix weights; a record is not necessarily a whole-table orbit. The reported 26,594,891 positive coordinate orbits are separate from labelled counts.

**What is independently checked:** an independently derived centered atlas, prefix enumeration, pruning, exact closure and parent equality; an independently implemented lower-corner raster solver; negative witnesses from actual contacts; positive checks of full directed sets, not merely sizes; positive 3D, near-positive, forged-equal-size, wrong-fixed-point, inverse-lookup, and other broken controls. These implementations share the same model and finite geometry, and some comparisons share identifiers/input tables; they are not independent human peer reviews or trusted-kernel formal proofs. Read the compact audit's MATHEMATICS.md, INPUTS.md, STAGE-A.md, STAGE-B.md, CONTROLS.md and REPLAY.md.

- [Final independent DONE receipts](../evidence/skydive-final-2026-12-26/c1-final-receipts.txt).
- [Original completion supplement (v1.2)](../evidence/skydive-final-2026-12-26/c1-completion-v1.2.tar.gz) and [Stage A frontier](../evidence/skydive-final-2026-12-26/c1-frontier-v1.tar.gz). Historical README calls its aggregate provisional; the subsequent independent receipts above resolve that specific pending computational check.
- [Independent compact audit](../evidence/skydive-final-2026-12-26/c1-independent-compact.tar.gz) retains source, controls, raw final receipts, and manifest-pinned inputs except the two explicitly omitted residual streams. Reproduction: extract, then `shasum -a 256 -c SHA256SUMS`; `python3 -B src/verify_inputs.py --compact`; `bash replay.sh demo` or `bash replay.sh check`. For modes requiring full residual streams, use REPLAY.md regeneration instructions or extract the [original input release](https://github.com/spirosrap/aperiodic-tilings/releases/tag/research-checkpoint-2026-12-26) and restore the two exact pinned files. The standalone independent mode regenerates the census; full modes can require substantial CPU and disk. At publication the complete stored-receipt ledger replay passed, including both final raster sweeps and zero unresolved labels ([log](../evidence/skydive-final-2026-12-26/independent-ledger-replay.log), [census](../evidence/skydive-final-2026-12-26/census.json), [raster summary](../evidence/skydive-final-2026-12-26/raster-sums.json)). No full C++ computation was rerun.

## Three finite certificates

The [registered v2 verification bundle](../evidence/skydive-final-2026-12-26/chair-registered-v2.zip) was replayed in an independent clean folder, including complete shell proofs, geometry, all positive witnesses and deliberately invalid controls. [Recorded replay](../evidence/skydive-final-2026-12-26/registered-v2-replay.log).

| Candidate | C1 contact counts | C2 full panel triples | First enclosures | Live | Dead | Compatible centre pairs |
|---|---|---:|---:|---:|---:|---:|
| B563 | 101 → 550 → 563 | 3,604 | 988,262 | 86,408 | 901,854 | 243,016 |
| F129 | 80 → 129 | 826 | 37,864 | 2,810 | 35,054 | 9,016 |
| F322 | 98 → 314 → 322 | 2,050 | 10,877,841 | 58,711 | 10,819,130 | 656,612 |

For these tables the finite C3 uniqueness and required sibling presence predicates were independently replayed. A local live enclosure is not necessarily globally realized. The separate 1032 control passes C1 (112 → 488 → 745) and C2 (3,692 triples), but fails U through a legal 83-tile counterexample with every possible parent blocked. This demonstrates why C1/C2 cannot substitute for C3.

Run `python3 -B verify.py --hashes` for package integrity, `python3 -B verify.py --core` for the finite U/Pr proofs, or `python3 -B verify.py` for the full replay (Python 3.9+, C++20, ~2 GB available memory).

**C2 observation:** with individual aligned whole unit-panel IDs and the full relative signed frame (g), a triple recovers its pose uniquely by (2t=m_a-gm_b), using doubled panel midpoints. This establishes C2 for an actual induced union of triples in the specified model. It does not hold for normal-only matching, partial contact, or reduced labels. [Portable C2 replay](../evidence/skydive-final-2026-12-26/C2-portable.zip).

## Draft global argument and separate results under review

The registered bundle describes nested embeddings (existence), forced parent clusters and consistency, common translation residue before halving, and iteration through every scale. If all those implications hold for every admitted marked tiling, a translation period must be divisible by every power of two, hence zero. The corresponding marked rotational symmetry group is finite. The [draft evidence map](../evidence/skydive-final-2026-12-26/draft-notes/README.md) identifies exact archive members and selected F129 proof artifacts. The finite certificates are completed; the **global argument is a written computer-assisted draft requiring specialist/formal review**, not a verified Lean theorem.

- [Global draft](../evidence/skydive-final-2026-12-26/draft-notes/global.md), [logic and obligations](../evidence/skydive-final-2026-12-26/draft-notes/logic.md), [earlier full proof draft and replay](../evidence/skydive-checkpoint-2026-12-26/chair-global-proof.zip).
- A separate [32-edge C3 classification draft](../evidence/skydive-final-2026-12-26/c3-live-draft.tar.gz) reports 335,669,304 U/Pr passes and 302,607,648 U failures on the 638,276,952 C1-positive labels. This is **not independently accepted here** as the final C3 classification; audit the universal reduction, live-lifting and written Pr definitions. The archive requires the separately released hashed original input.
- A [separate 68-table hierarchy draft](../evidence/skydive-final-2026-12-26/c1-failing-hierarchy-draft.tar.gz) investigates recognizability despite C1 failure. See also [F1010 separation example](../evidence/skydive-final-2026-12-26/draft-notes/separation.md). These leads need independent review and do not alter the finite C1 census.

## Stopped optional direct B563 cross-check

A separately implemented, unpruned direct two-shell search completed F129 but became computationally impractical on B563. Its additional run was stopped deliberately at 15:38 Athens after testing across seven computers. Of B563's 988,262 first enclosures, 725 had an empty required domain, 417 were ruled out by exhaustive direct DFS, 194 exceeded the bounded row time limit and remain deferred, and 986,926 were untested. These are disjoint recorded counts; **1,142 resolved, zero positive rows in this prefix-like subset, not a second complete C3 audit**. The completed registered v2 certificate remains separate. [Stopped checkpoint, code and restart instructions](../evidence/skydive-final-2026-12-26/b563-direct-stopped.tar.gz). A deferred or untested row is not dead; results are not extrapolated.

## Geometry and novelty boundary

The bare chair periodically tiles: the homomorphism (x\mapsto x_0+2x_1+4x_2+8x_3\pmod{15}) gives the 15 cells distinct residue classes, so translates by its kernel tile the lattice. Marks are essential to these constructions. For B563, F129 and F322 a separately replayed [panel obstruction](../evidence/skydive-final-2026-12-26/chair-panel-paths-v1.zip) shows independent rigid equality-of-state flush panels would admit an unwanted periodic assembly if all matching panels suffice for assembly. This does not rule out coupled corner/edge mechanisms or other geometry. Run `python3 -B check_panels.py` and optionally `python3 -B panel_compare.py`. A genuine geometric realization must also enforce registration, marking distinctions and all unintended placements under Euclidean motions. **No physical 4D monotile is claimed.**

Primary literature: [Kamenetsky's framework](https://arxiv.org/abs/2610.00916v1) and [pinned code/paper](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f), [Chair44](https://arxiv.org/abs/2609.19214), and [Goodman-Strauss's December 22 revision](https://arxiv.org/html/2612.27578v2#S4), which cites Xinyu Hu's announced strongly aperiodic chair monotiles in dimensions ≥4. Hu's manuscript was not located for comparison. Do not claim precedence, novelty, or contradiction without reviewing that work. The exact labelled computational census is a well-defined contribution of this notebook, not a priority claim.

## What should happen next

Do not spend further CPU repeating the entire C1 census. Prioritize reviewing the logical bridge from the completed finite certificates to global marked aperiodicity, independently verify the 32-edge C3 reduction, then pursue geometric realization or a proof of a stronger limited obstruction. A proof-producing, exact constraint solver is a more promising supplementary B563 check than another unrestricted brute-force run. Keep mathematical existence, recognizability, aperiodicity, and physical realization distinct.

Integrity: [SHA256SUMS](../evidence/skydive-final-2026-12-26/SHA256SUMS). The historical checkpoint and earlier experiments are retained.
