# Independent opposite singleton relaxation: definition and bounded pilot

26 December 2026. **Only 576 tables were tested** in this experiment. No full scan of the new family was launched. This is a finite registered/marked C1 question, not a theorem about existence of physical four-dimensional prototiles.

## 1. Exact model and variables

Retain the full-frame, homochiral lattice-chair model and C1 from the [quantified rejection note](c1-rejection-implication.md). The unit chair has occupied cells $U=\{0,1\}^4\setminus\{1111\}$. Motions are proper signed permutations (192 rotations) and integer translations. The full marking distinguishes frames; no frame quotient, reflection, arbitrary real translation, or change of tile shape is introduced. Touch means disjoint interiors and at least one shared unit panel.

The 16 reference children of $2C$ are:

- translated central child: $(I,\mathbf 1)$, fixed;
- for each of the 15 distinct outer indices $v\in U$, child $(D_v\pi_v,4v)$ where $D_v=\operatorname{diag}((-1)^{v_i})$ and $\pi_v\in S_4$ has parity $(-1)^{|v|}$. The outer zero child is **not** the translated central child. Since the unsigned coordinate permutations preserve the bare chair, independently changing these frames leaves the occupied-cell partition unchanged.

Let $\sigma=(0\ 1\ 2\ 3)$ cycle the coordinate indices, $e_i$ denote coordinate singleton vectors, and write $c(p)=\sigma p\sigma^{-1}$. Define the following complete list of independent permutation variables and dependent child frames; strings are coordinates in order 0,1,2,3. Permutations are represented as zero-based tuples in the code.

| Independent variable | Domain | Remaining frames determined by it |
|---|---|---|
| $\pi_{0000}$ | $I$ or $\sigma^2$ (the even centralizer of $\sigma$) | none |
| $\pi_{0001}$ | all 12 odd permutations | $\pi_{0100}=c^2(\pi_{0001})$ (retained opposite singleton pair $e_3,e_1$) |
| $\pi_{1000}$ | all 12 odd permutations | none; independent $e_0$ |
| $\pi_{0010}$ | all 12 odd permutations | none; independent $e_2$ |
| $\pi_{0011}$ | all 12 even permutations | $\pi_{1001}=c(\pi_{0011})$, $\pi_{1100}=c^2(\pi_{0011})$, $\pi_{0110}=c^3(\pi_{0011})$ |
| $\pi_{0101}$ | even permutations commuting with $\sigma^2$: (0,1,2,3), (1,0,3,2), (2,3,0,1), (3,2,1,0) | $\pi_{1010}=c(\pi_{0101})$ |
| $\pi_{0111}$ | all 12 odd permutations | $\pi_{1011}=c(\pi_{0111})$, $\pi_{1101}=c^2(\pi_{0111})$, $\pi_{1110}=c^3(\pi_{0111})$ |

The three nonsingleton orbits retain cyclic equivariance, and the singleton pair $e_3,e_1$ retains the half-turn relation. There is **no** assumed global cyclic or half-turn equivariance for the entire relaxed table. The two free singleton variables are independent; in particular no equation $\pi_{e_2}=c^2(\pi_{e_0})$ is imposed. The 4D rotational group used for tile motion is unchanged; the frame table restriction must not be confused with a restriction of admissible tile motions.

### Count, containment, and deduplication

There are

$$2\cdot12\cdot12\cdot12\cdot12\cdot4\cdot12=1,990,656$$

raw distinct labelled tables (995,328 per outer-zero branch). There is no quotient by coordinate relabelling. Equivalently, the unique full-cyclic base is recovered by completing the singleton orbit from the retained $e_3$ value, preserving all nonsingleton frames and the outer-zero choice. This recovers one of the 13,824 previous cyclic bases. Each base has $12^2=144$ ordered choices for $(\pi_{e_0},\pi_{e_2})$. Recovery gives an inverse to this parametrization: distinct coordinates cannot yield identical labelled frame tables, including across branches. Thus the count follows algebraically without enumerating 1,990,656 tables.

For each cyclic base, these 144 choices partition into:
- 1 original cyclic table;
- 11 strict one-orbit defects satisfying the half-turn equation but differing from the original cyclic value at $e_0$ (the [152,064-table result](full-singleton-relaxation.md));
- 132 off-half-turn choices, $12(12-1)$, genuinely outside those two earlier families.

The new family is a strict superset containing both previously excluded families: 13,824 + 152,064 = 165,888 previously excluded, 1,824,768 off-half-turn tables. These are counts of tables, not necessarily of geometrically inequivalent decorated tiles. The independence constraints and all other assumptions remain explicit.

## 2. Necessary C1 constraints (one-sided)

Use $L_1$ for actual contacts in one parent and $L_{k+1}=L_1\cup\bigcup_{p\in L_k}X(p)$, where $X(g,t)$ is the ordered cross-child contact language at parent pose $(g,2t)$. Both directions are included. Their finite least fixed point is $P_0$. All $L_k$ contacts occur in actual finite substitution patches. For any geometrically disjoint panel-touching parent pose $p=(G,T)$, let $D(p)$ be **all** ordered touching cross-child contacts, computed from the actual child frame table.

Full C1 implies an inverse-closed $Q\supseteq P_0$ with the necessary implication

$$\forall p=(G,T):\quad D(p)\subseteq Q\Longrightarrow [T\in2\mathbb Z^4\ \land\ (G,T/2)\in Q].$$

The quantifier is restricted to genuine parent motions and touching geometry. See the [full quantified definition and proof](c1-rejection-implication.md); full C1 also requires closure equality. A convenient finite Boolean constraint formulation has variables $z_q$ for each possible unit contact $q$, forces $z_q=1$ for $q\in P_0$, and equates variables for inverse poses. For each selected parent pose the clause is:

- even $T$: $\bigwedge_{q\in D(p)}z_q\Rightarrow z_{(G,T/2)}$;
- odd $T$: $\neg\bigwedge_{q\in D(p)}z_q$.

The latter says not all the prerequisites can be true. For a family-level solver these clauses would have to be guarded by the exact table-dependent geometric contact identities, not treated as uniform across varying frames. The pilot performs exact forward chaining for fixed tables rather than building a global SAT encoding.

**Inversion screen.** For $J=-I$ (proper in dimension four), let $t_i$ have zero in coordinate $i$ and ones elsewhere. Test legitimate parent configurations $(J,4t_i)$, $(J,2t_j)$, $(J,t_k)$ using the actual $D(p)$ at every step. If each dependency is present in the accumulated language, the first two force $(J,2t_i)$ and $(J,t_j)$, while the third forces a half-integer translation. The face-based derivation identifies candidate configurations; the checker never substitutes cyclic equivariance for actual prerequisites. Sound even if starting from just $L_2$, not the full $P_0$.

**Diagonal closure.** Use the eight proper diagonal parent rotations. For an admitted relative contact $(r,u)$ between reference child $i$ and transformed child $j$, solve the pose equation to get $G=h_i r h_j^{-1}$ and $T=\tau_i+h_i u-G\tau_j$. Verify parent disjointness, nonempty panel contact and every actual cross-child dependency. For even $T$, insert the forced contact and its inverse; for odd $T$, output the finite dependency chain. The 21,646 geometric templates are derived by integer cell/halo differences. Because every touching parent has a contacting child pair, the worklist discovers all such diagonal candidates whose full premises become admitted. This is exact only for the restricted diagonal operator. If needed, the pilot is allowed to apply the analogous 32 proper signed-cyclic parent rotations (86,652 templates); this rotation restriction does not assume that the table itself is cyclic-equivariant. No table reached this optional stage.

**Proof dependencies:** correct partition and registered marked motion model; actual finite-patch initial contacts; exact, complete cross-child disjointness and touching checks; correct affine composition, inverse and parity; the universal C1 implication. Induction on a saved chain then gives a contradiction at its odd translation. Missing transitions can leave false survivors but cannot invalidate a chain of genuine implications. Spurious contacts or omitted true prerequisites can invalidate rejection. Even absence of a witness under all these restrictions is only inconclusive; a C1 pass needs the full operator and equality, and a tiling theorem additionally needs the other certificate conditions and any geometric realization/global existence arguments. The local C1 failure does not imply nonexistence of a tiled space by some different rule system.

## 3. Predeclared deterministic coverage

The driver has no full-family mode. It uses cyclic base indices **0** (simple lexicographic control) and **6109** (the previously traced hard table 134419's base), in both outer-zero branches. It exhausts the 144 ordered singleton choices for each of these four fixed bases. This is 576 labelled tables (1/3456, approximately 0.02894% of the broader family), deliberately including all 48 earlier-family controls and 528 new off-half-turn cases. The test is not random, not representative of all bases, and provides no statistical extrapolation. The manifest and table list are written before testing.

| Membership | Level-2 inversion | Diagonal | Inconclusive | Tested |
|---|---:|---:|---:|---:|
| Earlier cyclic controls | 2 | 2 | 0 | 4 |
| Earlier strict controls | 42 | 2 | 0 | 44 |
| New off-half-turn | 524 | 4 | 0 | 528 |
| **Total** | **568** | **8** | **0** | **576** |

Neither later inversion levels nor signed-cyclic closure were needed. Each branch has 284 inversion and 4 diagonal rejections. Base 0: all 288 level-two inversions. Base 6109: 280 inversions and 8 diagonal rejections. All 44 strict controls matched the saved table IDs and first-stage classifications; the four cyclic controls also rejected. The previously expanded table 134419 reappeared with the same 8-step odd-offset chain. There were **zero inconclusive tested tables**, but 1,990,080 tables were untested in this pilot, including 1,824,240 previously unexcluded off-half-turn tables. Accounting for the earlier disjoint exhaustive exclusions, only 165,888+528=166,416 distinct tables of this family are known excluded by these results. No remaining family-wide conclusion follows.

## 4. New representative witness and independent audit

New non-half-turn table `4249b768377274c5ff07b53212f90673f240aad8edf61a87453b4014bfbf8050`, base 6109, zero identity, odd permutation slots (3,8): $\pi_{1000}=(1,0,2,3)$, $\pi_{0010}=(2,3,1,0)$, in zero-based tuple notation. They violate the half-turn conjugacy equation. The 103 base contacts occur in the explicit level-two patch; eleven aligned diagonal implications force the contacts used by step twelve:

- terminal parent $G=\operatorname{diag}(-1,1,-1,1)$, $T=(0,0,7,0)$, hence $T/2=(0,0,7/2,0)$;
- exactly four touching child pairs (3,3), (4,4), (7,7), (8,8) in central-first lexicographic outer indexing, disjoint parents;
- required relative translations respectively (0,1,0,0), (0,0,0,1), (0,0,0,1), (0,1,0,0), with the corresponding rotations and reverse contacts checked in the accumulated language.

[Expanded JSON](../evidence/independent-singletons/representative-new-diagonal.json) lists the complete frame table, every seed contact, all 12 steps, exact poses, adjacent cell witnesses, prerequisites and conclusions.

Separate replay code does not import the finder, parent templates or inversion heuristic. It independently materializes actual finite substitution patches: 256 chairs for level two and 4,096 for level three where needed, computes ordered local contacts by cell ownership, and independently solves relative affine poses. It tests actual parent occupancy and all face-adjacent child pairs for every saved chain, then checks membership in the accumulated language and terminal odd parity. All 576 rejections passed. Empty-initial-language and missing-terminal-offset corruption controls were rejected. This independently establishes the negative certificates, not an independent proof of global C1 equivalence or an exhaustive audit of the new family. Low-level signed-axis parity helpers are shared; the patch construction and contact/relative-pose computation are separate.

## 5. Reproduce

Run from repository root, Python 3.10+, standard library only. Both entry points are bounded to the saved pilot:

```bash
python3 experiments/independent_singletons_pilot.py
python3 experiments/replay_independent_singletons_pilot.py
```

- [Pilot manifest](../evidence/independent-singletons/manifest.json)
- [All 576 exact tables](../evidence/independent-singletons/tables.jsonl)
- [All compact rejection chains](../evidence/independent-singletons/results.jsonl)
- [Counts by branch, base and membership](../evidence/independent-singletons/summary.json)
- [Run log](../evidence/independent-singletons/run.log) (2.624 s)
- [Independent replay log](../evidence/independent-singletons/replay.log) (7.065 s)
- [Inconclusive list, empty](../evidence/independent-singletons/inconclusive.jsonl)

The old control batches are read only at the four selected bases, not scanned or re-evaluated across the prior family. The broader raw count is algebraic. Further computation would require a new decision; this pilot stops here.
