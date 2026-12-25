# Four additional hard bases: bounded pilot and common witness structure

26 December 2026. This is the proposed follow-up in the [phase handoff](phase-handoff.md), in precisely the [independent-opposite-singleton model](independent-singletons-pilot.md). **1,152 tables tested; no additional candidate scan or full 192-rotation test launched.** The full test was conditional on a restricted survivor; none appeared.

## Preselection and coverage

Read the existing 75 strict-relaxation witness batches (152,064 saved records), selecting only the 256 already recorded as diagonal-stage rejections, which have 128 distinct cyclic base indices. This reads metadata, not new geometry or a new scan. Exclude bases 0 and 6109 used in the earlier 576-table pilot, take the first four distinct indices in ascending numerical order: **96, 104, 108, 116**.

Each has a previous hard control in both outer-zero branches. Their saved strict-table indices, by branch, are:

| Base | Identity | Half-turn |
|---|---:|---:|
| 96 | 2117 | 2128 |
| 104 | 2293 | 2304 |
| 108 | 2381 | 2392 |
| 116 | 2557 | 2568 |

The preparatory command froze the selection-source records, full table list, canonical IDs and manifest with source/inputs/code SHA-256 **before** starting any tests. The four bases share representative frames at 0001 and 0011, with a two-by-two variation at 0101 and 0111; thus their similarity follows from the preselection rule, not random sampling. Test both outer-zero branches and all $12^2=144$ ordered pairs of odd permutations at $e_0,e_2$, holding remaining orbit constraints fixed. This gives $4\cdot2\cdot144=1,152$ distinct labelled tables; no prior pilot identity overlaps. Each base/branch contains 1 cyclic, 11 strict and 132 off-half-turn tables. The whole batch has 8 cyclic controls, 88 strict controls and 1,056 new off-half-turn cases. The full family has 1,990,656 tables. The 300-second ceiling is checked between completed tables; atomic checkpoint files are written every 144 and at completion. No cutoff was reached.

## Exact result

| Membership | Level-two inversion | Diagonal closure | Restricted inconclusive | Tested |
|---|---:|---:|---:|---:|
| Cyclic controls | 0 | 8 | 0 | 8 |
| Strict controls | 80 | 8 | 0 | 88 |
| New off-half-turn | 1,040 | 16 | 0 | 1,056 |
| **Total** | **1,120** | **32** | **0** | **1,152** |

Every base/branch block has 140 inversion and four diagonal exclusions; no later inversion or signed-cyclic stage was needed. All 88 saved strict IDs and first-stage classifications matched, including the eight motivating hard controls; all eight cyclic controls rejected. The separate explicit-patch checker replayed every negative witness, verified complete coverage and membership, and rejected two deliberately corrupted proofs (empty seed language and missing terminal odd offset). Prior 3D positive model controls remain in the [earlier audit](independent-cyclic-audit.md); not rerun here.

No selected table was untested or inconclusive. **No table passes C1; no 192-rotation closure was run.** The 1,152-table batch took 6.056 seconds; separate replay took 17.229 seconds. Cumulative distinct exclusions and untested accounting:

| Disjoint family | Exact size | C1 exclusions (replayed) | Untested overall |
|---|---:|---:|---:|
| Cyclic | 13,824 | 13,824 | 0 |
| Strict half-turn defects | 152,064 | 152,064 | 0 |
| Off-half-turn | 1,824,768 | 1,584 (528 + 1,056) | 1,823,184 |
| **Total** | **1,990,656** | **167,472** | **1,823,184** |

Untested overall means never checked in these experiments, not an inconclusive restricted result and not a positive exact C1. The controlled pilot is intentionally biased toward previously difficult bases and cannot estimate the survival fraction of the entire family.

## Common witness structure (analysis of saved proofs only)

**Inversion:** all 1,120 proofs use the same three-parent chain from the [face obstruction lemma](c1-rejection-implication.md#inversions-three-step-chain), and the terminal contact always uses child pair (1,1), the outer-zero child. The first face translations are (0,4,4,4) in 948 selected witnesses, (4,0,4,4) in 128, (4,4,0,4) in 29, and (4,4,4,0) in 15. These are selected proof frequencies, not a count of every possible face obstruction.

**Diagonal:** each of the eight fixed base/branch blocks exhibits exactly the same four inversion survivors: zero-based lexicographic odd-permutation indices

$$\{5,10\}\times\{1,6\},$$

i.e. $e_0\in\{(1,3,0,2),(3,1,2,0)\}$ and $e_2\in\{(0,2,1,3),(2,0,3,1)\}$. The other 140 pairs in each block have an explicit level-two inversion proof. All 32 diagonal chains have 10–14 steps. They share the following four aligned parent configurations (signed one-based axes; order need not be identical across chains):

| Parent frame | Translation |
|---|---|
| (-1,2,-3,4) | (4,0,0,0) |
| (-1,2,-3,4) | (2,0,0,0) |
| (-1,2,3,-4) | (4,0,0,0) |
| (1,-2,-3,4) | (0,4,0,0) |

All terminate at the **same diagonal rotation** $G=\operatorname{diag}(-1,-1,1,1)$ and either $T=e_0$ (16 chains) or $T=e_1$ (16 chains). The choice of terminal axis matches the free $e_2$ permutation slot: slot 1 gives $e_0$, slot 6 gives $e_1$. All 32 terminal poses have precisely the four cross-child pairs (1,1), (2,2), (3,3), (4,4), corresponding to outer indices 0000, 0001, 0010, 0011. There are four distinct sets of required relative poses, one per outer-zero branch and e2 slot, unchanged across all four selected bases and either e0 slot. The full explicit sets are in [structure-summary.json](../evidence/four-hard-bases/structure-summary.json). The 32 checked full sequences with cell witnesses are in [expanded-hard-witnesses.jsonl](../evidence/four-hard-bases/expanded-hard-witnesses.jsonl).

### A targeted symbolic constraint suggested by the data

This terminal geometry admits a general **necessary C1 clause** for the same registered/dissected chair model, without assuming global cyclic symmetry. For $G=\operatorname{diag}(-1,-1,1,1)$ and $T=e_j$, $j\in\{0,1\}$, the unmarked parent cell set is $\{0,1,2,3\}^4$ minus the upper corner $\{2,3\}^4$. For $T=e_0$, the transformed parent's first two lower-cell coordinates are $(-u_0,-u_1-1)$. Thus its second coordinate is at most -1 while the original parent's is nonnegative: interiors are disjoint. Panel contacts can occur only between original cells with $(x_0,x_1)=(0,0)$ and transformed cells with $(0,-1)$, with equal last two coordinates. These preimage cells also have their first two coordinates zero. For $T=e_1$ interchange the two coordinate roles. The last two coordinates run through all four-by-four possibilities, partitioned by the four outer child choices with $v_0=v_1=0$; the central child does not reach this face. Permuting a child's unsigned frame does not change its cell occupancy. Consequently the full set of touching child pairs is exactly the four same-index pairs for any permitted frame table.

Denote those children by $(h_i,\tau_i)$, $i=1,2,3,4$. Their first two translation coordinates vanish, so $(G-I)\tau_i=0$. The relative contacts required by this odd parent are therefore

$$q_i^{(j)}=\left(h_i^{-1}Gh_i,\ h_i^{-1}e_j\right)\quad(i=1,2,3,4),$$

along with their inverses (here each is self-inverse). These depend only on the frames of these four children, not on the rest of the substitution table. Since $T/2\notin\mathbb Z^4$, the full C1 implication forces the clause

$$\neg\left(\bigwedge_{i=1}^{4} [q_i^{(j)}\in Q]\right),\qquad j=0,1.$$

Here $Q$ is an inverse-closed necessary contact language containing $P_0$ and all admitted even-parent consequents. The clause does not assert that any of its four premises is present for an untested table. The shared aligned steps and conditional terminal signatures suggest a tractable next proof task: derive sufficient finite-level contact conditions for these prerequisites in terms of the remaining orbit variables, then use guarded clauses for exact family-level exclusion. The already known inversion-face clauses supply the complementary early obstruction. This structural reduction is more useful than enlarging the batch, but the observed four-pair rectangle is proven only for the tested eight blocks. In particular, the earlier base 6109 has a different rectangle. No claim that the rectangle, terminal proof, or its aligned precursors exhaust other bases.

## Checker scope and reproduce

The negative proof implication and obligations are unchanged from the [formal note](c1-rejection-implication.md) and [handoff](phase-handoff.md). The worklist uses exact integer geometry and actual frame-dependent prerequisites, no assumed cyclic equivariance. Replay imports independent explicit-patch and direct contact/relative-pose code from `replay_independent_singletons_pilot.py` and shared `audit_cyclic_independent.py` helpers for occupied cells, child/frame construction, parity/determinant, signed directions, canonical tuple encoding, and orbit/base reconstruction. It independently recomputes saved input identity, retained-frame domains, membership, full selected Cartesian product, nonoverlap with the earlier pilot, and each witness using actual finite patch contacts (levels two or three for all observed cases). It does not import the search or geometric parent-template finder. Shared model/helpers and conditional C1 logic remain dependencies; no claim of a formal verification or a fully independent model implementation. The structure summarizer reads only saved witness artifacts.

Python 3.10+, standard library, from repository root:

```bash
# Freeze exactly the four selected bases and 1,152 input tables:
python3 experiments/four_hard_bases_pilot.py prepare
# Run exactly those inputs, not the full family:
python3 experiments/four_hard_bases_pilot.py run
# Independent finite witness replay (can run on published artifacts alone):
python3 experiments/replay_four_hard_bases.py
# Analyze saved proof structure only:
python3 experiments/summarize_four_hard_witness_structure.py
```

Artifacts in [evidence/four-hard-bases/](../evidence/four-hard-bases/):
- [Manifest](../evidence/four-hard-bases/manifest.json), [selection source](../evidence/four-hard-bases/selection-source-diagonal.jsonl), [all input tables](../evidence/four-hard-bases/tables.jsonl).
- [Compact witnesses](../evidence/four-hard-bases/results.jsonl), [summary](../evidence/four-hard-bases/summary.json), [inconclusive](../evidence/four-hard-bases/inconclusive.jsonl) and [pilot-untested](../evidence/four-hard-bases/untested-pilot.jsonl) (both empty).
- [Replay log](../evidence/four-hard-bases/replay.log), [run log](../evidence/four-hard-bases/run.log), [structure summary](../evidence/four-hard-bases/structure-summary.json), [all compact dependency structures](../evidence/four-hard-bases/witness-structure.jsonl), [expanded hard witnesses](../evidence/four-hard-bases/expanded-hard-witnesses.jsonl).

**Decision:** stop. All 1,152 rejected; no complete 192-rotation C1 test is triggered. The bare chair has periodic translational tilings. These are conditional exclusions of this matching-rule mechanism, not a proof that any 4D tiling exists or that a 4D monotile cannot exist. A positive marked result still requires exact full C1 closure/equality, C2, C3, global existence, unique hierarchy/recognizability and the symmetry argument; a physical shape requires separate geometric realization.
