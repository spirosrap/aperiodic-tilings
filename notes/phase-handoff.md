# Research handoff — marked 4D chair, 26 December 2026

**Phase closed.** This is a documentation-only checkpoint of the audited experiment at commit [`ffae1fc`](https://github.com/spirosrap/aperiodic-tilings/commit/ffae1fc0912ea86ead135622f05f3c23921edea5). No extra scan, enumeration, or replay was run for this handoff. The target is the C1/C2/C3 mechanism of the [pinned upstream paper](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.tex), not a general claim about four-dimensional monotiles.

## Model and claim boundary

- The bare chair has cells $U=\{0,1\}^4\setminus\{1111\}$ and shape $C=\bigcup_{v\in U}(v+[0,1]^4)$. Work with homochiral fully marked frames, the proper signed-permutation group $B_4^+$ (192 rotations) and integer translations. Contacts require disjoint interiors and a shared unit codimension-one panel; mere edge/corner contact does not count.
- The fixed 16-child partition of $2C$ consists of the translated central child $(I,\mathbf 1)$ and the 15 outer placements $(D_v\pi_v,4v)$, where $D_v=\operatorname{diag}((-1)^{v_i})$ and $\operatorname{sgn}(\pi_v)=(-1)^{|v|}$. Frames remain distinct labels; no quotient by coordinate relabelling, unmarked equivalence, reflection or arbitrary real motion is taken.
- Write $\sigma=(0\ 1\ 2\ 3)$. The outer-zero frame is $I$ or $\sigma^2$; the orbit representatives 0011 and 0111 have 12 even and 12 odd permutations respectively, propagated by cyclic conjugation. The alternating orbit representative 0101 has four even permutations commuting with $\sigma^2$, propagated likewise. The retained singleton $e_3$ has 12 odd choices, determining $e_1$ by half-turn conjugation. The opposite singletons $e_0,e_2$ each independently have all 12 odd choices. No global cyclic or half-turn symmetry of the relaxed table is assumed. The retained $e_3$ and other orbits uniquely recover its cyclic base. See the [full variable/domain table](independent-singletons-pilot.md#1-exact-model-and-variables).
- Initial contacts $P_0$ are the least fixed point of substitution contacts, obtained from actual finite patches. For each genuine touching parent pose $(G,T)$, $D(G,T)$ is its **complete** ordered cross-child contact set. Exact C1 requires offset-free coarsening to a stable $P^*$ with $\Sigma(P^*)=2P^*$, where $\Sigma(Q)$ is the parent poses with $D(G,T)\subseteq Q$. In particular, C1 implies an inverse-closed $Q\supseteq P_0$ satisfying $D(G,T)\subseteq Q\Rightarrow T\in2\mathbb Z^4$ and $(G,T/2)\in Q$. A finite chain of actual prerequisites ending at odd $T$ contradicts that implication. The [quantified proof](c1-rejection-implication.md) applies without equivariance. Restricting parent rotations to inversion, diagonals or signed cyclic rotations can miss a rejection, but a genuine odd-offset proof is sound. Spurious prerequisites, omitted contacts or incorrect geometry would invalidate it.

**The bare chair admits periodic tilings**, even by translations alone: the homomorphism $f:\mathbb Z^4\to\mathbb Z/15\mathbb Z$ given by $f(x)=x_0+2x_1+4x_2+8x_3\pmod{15}$ maps the 15 cells $U$ bijectively to the residues 0 through 14 (the deleted corner has binary value 15). Every integer cell has a unique expression $u+k$, $u\in U$, $k\in\ker f$. Thus translations by the full-rank lattice $\ker f$ partition the cells, and their unit cubes tile $\mathbb R^4$ with periods in that lattice. This example does not impose the frame matching rules. It separates the unmarked shape from the proposed hierarchy-enforcing decoration.

## Exact counts and controls

The broader family contains $13,824\cdot12^2=1,990,656$ distinct labelled tables, 995,328 per outer-zero branch. Per cyclic base: one cyclic table, eleven strict half-turn defects, 132 off-half-turn pairs.

| Disjoint membership | Family size | Previously or newly excluded by replayed C1 witnesses | Still untested |
|---|---:|---:|---:|
| Cyclic | 13,824 | 13,824 | 0 |
| Strict singleton relaxation | 152,064 | 152,064 | 0 |
| Off-half-turn | 1,824,768 | 528 | 1,824,240 |
| **Total** | **1,990,656** | **166,416** | **1,824,240** |

Prior exhaustive counts: cyclic 13,428 inversion + 300 diagonal + 96 signed-cyclic; strict relaxation 141,368 depth-two inversion + 10,308 depth-three + 132 later inversion + 256 diagonal. Both disjoint earlier families were independently replayed. Prior 3D positive model control: exact C1 contact sizes 30 → 44 → 44; pinned upstream C2/C3 passed (135 facet triples; 33 enclosures, 15 live, 18 dead, no cutoff). The latter is a reproduction of the upstream certificate, not an independently verified implementation of all C2/C3 logic.

The predeclared pilot used base indices 0 and 6109, both outer-zero branches, all 144 ordered pairs per base/branch (576 total, 1/3456 of the broader family):

| Pilot membership | Level-2 inversion | Diagonal | Inconclusive |
|---|---:|---:|---:|
| 4 cyclic controls | 2 | 2 | 0 |
| 44 strict controls | 42 | 2 | 0 |
| 528 new off-half-turn tables | 524 | 4 | 0 |
| **576 tested** | **568** | **8** | **0** |

All 44 strict controls matched saved IDs and first-stage classifications; all four cyclic controls rejected; table 134419 reproduced its eight-step odd-offset chain. All 576 proofs replayed. Corruption controls with empty initial language and a missing terminal offset were correctly rejected. The pilot had no later inversion or signed-cyclic stage executions. It was deterministic, not random or representative. It tested 576 tables, leaving 1,990,080 untested *by this run*, of which 165,840 had already been excluded by the earlier exhaustive studies. Hence **1,824,240** genuinely untested and unresolved across these studies, not a count of C1 survivors. No tested table remains inconclusive, and no C1 pass was found.

## Reproducibility and independence

From a clean checkout of the recorded experiment commit, Python 3.10+ standard library:

```bash
git clone https://github.com/spirosrap/aperiodic-tilings.git
cd aperiodic-tilings
git checkout ffae1fc0912ea86ead135622f05f3c23921edea5
# Replay the already saved, bounded pilot (not a new search):
python3 experiments/replay_independent_singletons_pilot.py
# Optional regeneration of the SAME 576-table pilot only:
python3 experiments/independent_singletons_pilot.py
python3 experiments/replay_independent_singletons_pilot.py
```

These are instructions for a future reproducer, not commands executed for this handoff. Neither entry point has a full-family mode. The previous full relaxation can be replayed from saved batch evidence using `python3 experiments/replay_full_singleton_relaxation.py --input evidence/full-singleton-relaxation --workers 6`; that is substantially larger and is not necessary for the pilot.

| Artifact | Path |
|---|---|
| Definitions and proof | [notes/independent-singletons-pilot.md](independent-singletons-pilot.md), [notes/c1-rejection-implication.md](c1-rejection-implication.md) |
| Prior exhaustive results | [notes/independent-cyclic-audit.md](independent-cyclic-audit.md), [notes/full-singleton-relaxation.md](full-singleton-relaxation.md) |
| Pilot inputs and identities | [evidence/independent-singletons/manifest.json](../evidence/independent-singletons/manifest.json), [tables.jsonl](../evidence/independent-singletons/tables.jsonl) |
| All compact certificates and counts | [results.jsonl](../evidence/independent-singletons/results.jsonl), [summary.json](../evidence/independent-singletons/summary.json), [inconclusive.jsonl](../evidence/independent-singletons/inconclusive.jsonl) |
| New explicit representative | [representative-new-diagonal.json](../evidence/independent-singletons/representative-new-diagonal.json): 12 steps ending at $G=\operatorname{diag}(-1,1,-1,1)$, $T=(0,0,7,0)$, $T/2\notin\mathbb Z^4$ |
| Earlier expanded representative | [evidence/formal-c1/trace-134419.json](../evidence/formal-c1/trace-134419.json) |
| Logs | [run.log](../evidence/independent-singletons/run.log) (2.624 s), [replay.log](../evidence/independent-singletons/replay.log) (7.065 s) |
| Prior strict proof batches | [evidence/full-singleton-relaxation/batches/](../evidence/full-singleton-relaxation/batches/), [replay.log](../evidence/full-singleton-relaxation/replay.log) |

The replay is **algorithmically separate for negative witnesses**, not a wholly independent implementation of the model or a formally verified proof assistant. It imports the same `audit_cyclic_independent.py` utilities for child placements/frame encoding, unit-cell set, signed directions, parity/determinant, canonical table keys and serialization. It shares the assumed chair partition, lattice registration and the C1 implication. But it does not import the finder, closure templates or inversion search. It explicitly builds level-two or level-three patches (256/4,096 chairs), derives contacts by cell ownership, computes affine relative poses separately, checks actual parent occupancy and every face-adjacent child pair, and verifies each chain's admitted antecedents and final odd offset. It checks table hashes, choice slots, coverage and matching records; the generator checks retained-orbit domain constraints and membership against its recovered cyclic base. It does not independently reconstruct every retained orbit variable from the base index. Negative seed soundness is based on patch occurrence, not equality of two implementations of the entire fixed point. Shared helper/model bugs and the mathematical applicability of C1 remain assumptions to audit.

## Positive-result obligations (not achieved in 4D here)

1. **Exact C1:** for a fixed candidate compute the true full $P_0$, enumerate every admissible parent rotation (all 192 proper frames in this model) and translation, check complete geometry/dependencies, and certify no offsets, least fixed point and *both directions* of $\Sigma(P^*)=2P^*$. A restricted closure survivor, incomplete run or timeout is not a pass.
2. **C2:** independently compute the induced unit-panel/facet triples $F^*$; enumerate all touching unit poses and establish the exact equality $P_{F^*}=P^*$ (no extra allowed pose and no missing valid pose).
3. **C3:** exhaust all compatible panel-covering one-shell enclosures and second-shell completions. Classify dead only by exhaustive failure; every live enclosure must force exactly one compatible parent (U), with all children present after the required compatible central-child enclosure (Pr). Timeouts are unresolved, and neither uniqueness nor presence may be presumed by the search.
4. **Global existence:** show at least one legal infinite tiling covering all of $\mathbb R^4$. For this mechanism, a possible route after verified language compatibility is expanding legal supertile patches, translated by integer vectors to contain growing balls, followed by a local compactness argument using the finite frame alphabet. Establish coverage/legality and convergence explicitly; local examples alone do not prove existence.
5. **Recognizability:** for every legal global tiling, use C2/C3 to force a unique complete parent containing each tile and consistency between neighboring parents. C1 coarsening equality allows induction to unique nested partitions at every dyadic scale, not merely an example of a substitution hierarchy chosen by hand.
6. **Aperiodicity:** establish that every admitted tiling has that symmetry-equivariant hierarchy. Any fixed translation would preserve all levels, eventually overlap the interior of an arbitrarily large supertile with its translate, and thus have to fix that bounded supertile; the translation is zero. For strong aperiodicity, every registered symmetry has finite-order signed-permutation linear part, so an appropriate power is a translation; no infinite-order symmetry (including screw motions). This is conditional on global existence, registration and recognizability.
7. **Physical realization:** to claim a single undecorated Euclidean polyhedral monotile, construct geometric markings and prove they enforce precisely the matching rules, homochirality and registration under the intended full Euclidean motions, with no unintended contacts, gaps or additional tilings. A marked lattice result does not itself establish that realization.

The finite odd-offset witnesses refute the particular C1 mechanism under the exact stated assumptions. They establish neither absence of legal tilings nor absence of other mechanisms, rules or shapes. The bare chair's periodic tilings are not a counterexample to a hypothetical successful decorated construction. The pilot proves neither a new tiling nor global tile nonexistence.

## Prioritized next test — proposed only, not authorized or run

Use the prior saved **diagonal-stage** certificates from the full strict relaxation to identify hard cyclic bases (their strict defects survived the inversion filter). Select the four smallest *distinct* base indices in those saved records, excluding 0 and 6109. Freeze these IDs and the input manifest before running. For each selected base in both outer-zero branches, test every ordered singleton pair (144 per base/branch): at most **1,152 distinct tables**, 96 previous controls and 1,056 off-half-turn tables, all outside the last pilot. Use the same exact inversion/diagonal/signed-cyclic sequence with independent proof replay; stop at the finite batch boundary (or a declared five-minute wall-clock ceiling, with an atomic completed-table checkpoint). No new full-family scan.

**Decision point:** if any restricted survivor remains, stop and study one deterministically selected survivor with the full 192-frame exact C1 operator in a separately bounded follow-up; no claimed pass before complete equality. If the whole bounded batch rejects, stop and compare the new odd-offset dependencies across distinct hard bases, seeking a guarded structural constraint that can provably exclude entire families rather than commissioning larger samples. A timeout is not an exclusion. This test is selected for information about hard cases, not to estimate the family-wide survival rate.
