# Independent audit of the cyclic-family C1 exclusion

**Audit date:** 26 December 2026 (Athens)  
**Audited project revision:** `acd06d43a44fb3a3b613938a82abeb684ced23bc`  
**Pinned upstream:** Dmitry Kamenetsky's [Monotile-RN](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f), commit `b174f72a00bf542e06274ce81aa9041e99b3e23f`, accompanying [preprint](https://arxiv.org/abs/2610.00916).

## Executive conclusion

**Pass, with a narrow and explicit scope.** We independently generated all **13,824** homochiral full-frame cyclic-equivariant assignments with the translated central child's frame fixed to identity. Every table violates the strong C1 coarsening-closure requirement. The proof audit re-derived and directly checked the inversion witnesses for 13,428 candidates and independently regenerated the initial contact language and replayed all 396 stored hard-case certificates. Every count agrees with the original results; no sampling, timeouts, or heuristic cutoffs were used in the audit.

This does **not** prove that no four-dimensional aperiodic chair or monotile exists. It does not prove that these bare chairs cannot tile, or even that marked hierarchical tilings are absent. It excludes a particular sufficient-certificate mechanism, C1, within a specific family of substitutions. A locally admissible pair of supertiles is enough to violate C1, even if that pair cannot occur in a global tiling.

## 1. Model, coordinates and allowed motions

Let `U = {0,1}^4 \ {1111}` and let the unmarked chair `C` be the union of the 15 closed unit hypercubes indexed by U. Equivalently it is the side-2 hypercube with its upper corner removed (up to the convention for closed shared boundaries). Tiles occupy distinct unit-cell interiors and may share boundary panels. A contact requires a full unit codimension-one panel (in four dimensions, a cubic facet panel); touching merely an edge or a vertex imposes no pair-contact constraint in this model.

A marked pose is `(g,t)`, where `g` is a signed permutation of the four coordinate axes, determinant +1, and `t ∈ Z^4`. There are `2^3 · 4! = 192` proper rotations preserving the cubic lattice. We fix a handedness, allowing integer translations and these proper rotations; no arbitrary continuous rotations, fractional translations, or individual reflections. If one mirrors the whole construction, the relative homochiral comparison remains the same. We do not assert exclusion for non-lattice registration, independent reflections, or continuous placement. The frame marking is **full** (H trivial), so even symmetries of the unmarked chair are distinguished as marked orientations. This is different from quotienting the marking by a group.

The published storage uses doubled cell centers `2u+1` and applies `g(2u+1)+2t`. The independent code instead uses ordinary integer unit-cell lower corners; in a reflected coordinate the lower endpoint of `[u,u+1]` becomes `-u-1`, which handles boundary geometry exactly.

The scale-two parent `2C` consists of 16 chairs:
- The translated central child has pose `(I,(1,1,1,1))`.
- For each `v ∈ U` the outer child has pose `(D_v π_v,4v)`, with `D_v=diag((-1)^{v_i})` and coordinate permutation `π_v∈S4`. Its parity must be `(-1)^{|v|}` so the motion is proper.
- Every unsigned permutation preserves the *bare* C, so different choices do not change the partition of its 240 unit cells; they change the marking and contacts.

There are twelve permitted π choices for each of fifteen outer children without equivariance, i.e. `12^15` frame assignments with this fixed central child. The outer child v=0000 is a **different** child from the translated center. That distinction matters for the family count.

Let σ=(0 1 2 3), a coordinate relabeling. We impose `π_{σv} = σ π_v σ^{-1}` (using the same relabeling convention throughout). The **substitution table**, not every tiling, is equivariant under ⟨σ⟩. This condition does not restrict the marked poses of actual tiles to cyclic rotations. The 8 diagonal and 32 signed cyclic rotations used in some rejection filters are subsets of possible parent witnesses, **not** the model's allowed-motion group.

## 2. Why 13,824 is exhaustive

Split the outer bit vectors into the five cyclic orbits:

| Outer orbit | Size | Options for representative | Reason |
|---|---:|---:|---|
| 0000 | 1 | 2 | Centralizer of σ consists of its four powers; identity and σ² are even. |
| A single 1 | 4 | 12 | Trivial stabilizer, odd permutations. |
| Two adjacent 1s | 4 | 12 | Trivial stabilizer, even permutations. |
| Two opposite 1s | 2 | 4 | Stabilizer ⟨σ²⟩; four even elements commute with the double transposition. |
| Three 1s | 4 | 12 | Trivial stabilizer, odd permutations. |

The stabilizer condition is necessary and sufficient for the representative frame to extend consistently over an orbit. Choices on distinct orbits are independent. Hence `2×12×12×4×12 = 13,824`. Each branch (outer-zero identity or outer-zero σ²) has 6,912. Identity and σ² are not related by coordinate relabeling because they have different cycle types. The pinned upstream enumerator's extra restriction on the zero-index outer child yields only the identity branch.

The independent code constructs the orbits and stabilizers from permutations rather than using the upstream enumerator. It verifies every assigned parity, every equivariance equation, table-key uniqueness, and branch sizes. No quotient by isometry was applied; these are distinct marked tables, not necessarily inequivalent shapes. Exhaustiveness is within the stated model, not the 12^15 unrestricted tables.

## 3. What a C1 exclusion certificate means

Let `P0` be the least fixed point of actual touching relative poses in the substitution hierarchy. Starting from within-parent contacts, expand each touching parent pair into its children, add the resulting cross-parent contacts, and repeat. Bounded geometric touches give a finite state space. All contacts are considered as ordered poses, with inverse poses present. This is a direct shape-and-frame calculation, not a guess about arbitrary global tilings.

For a proposed pair of touching, nonoverlapping level-one parents with relative pose `(G,T)`, let `D(G,T)` denote *all* relative marked contacts of cross-parent children, derived from exact unit-cell occupancy and face adjacency. C1 requires:

- Whenever `D(G,T) ⊆ P*` for a closed extension P* of P0, all coordinates of T must be even.
- If so, `(G,T/2)` must belong to P*; exact closure requires that the coarsened parent language agree with P*. An odd coordinate violates integer registration.

A finite chain begins at genuine P0 contacts. For each admitted aligned parent, add the forced halved contact (and inverse); an eventual admitted odd parent contradicts C1 for *every* such closed extension. The checker verifies non-overlap, at least one full-panel contact, completeness of the touching-child-pair list, membership of every antecedent in the accumulated language, proper rotation, and the even/odd step logic. Extra inverse poses are sound because contacts are ordered and coarsening-closed P* includes the inverse pair. One witness suffices; proving that no witness was found by a restricted filter is not enough.

This is the strong C1 condition of the audited mechanism. Failure does not imply no legal tilings, no periodic tiling, nor no possible aperiodicity proof with other matching rules or less stringent hierarchy conditions. C2 (local panel rules realize the pose language exactly) and C3 (unique complete parent forced by live two-shell neighborhoods) are not established by C1, even when it passes. Existence of an infinite legal tiling and absence of **all** appropriate symmetries are separate proof obligations.

## 4. Independent check and exact results

The [audit implementation](../experiments/audit_cyclic_independent.py) imports none of the earlier geometry, filter, or upstream certificate code. It uses signed one-based axes with its own composition/inverse formulas, ordinary cell lower coordinates, direct integer cell-owner maps rather than the earlier bitset geometry, and a queue-based contact-language expansion. For early rejections it independently constructs and validates the complete three-step inversion chain, trying coordinate axes. For the hard cases it independently recomputes full P0, compares equality with the committed artifact, checks frame-table/index identity, and replays the exact stored contact-chain steps. It verifies every hard artifact appears exactly once and no early-rejected table was wrongly recorded as a survivor.

| First rejecting stage | Identity branch | Half-turn branch | Total |
|---|---:|---:|---:|
| Level-two inversion witness | 5,448 | 5,448 | 10,896 |
| Level-three inversion witness | 1,264 | 1,248 | 2,512 |
| Full fixed-point inversion witness | 0 | 20 | 20 |
| Eight proper diagonal rotation closure | 152 | 148 | 300 |
| 32 proper signed cyclic rotation closure | 48 | 48 | 96 |
| **Total rejected** | **6,912** | **6,912** | **13,824** |
| Inconclusive | 0 | 0 | 0 |

13,428 independently constructed inversion proofs plus 396 stored hard-case proofs replayed, accounting for the entire independently enumerated family. No numerical tolerance, random sampling, probabilistic coverage extrapolation, or search limit in this count. The Mac replay took about 13 seconds on six workers; timing is hardware-dependent.

### Controls

1. **Positive model control:** independent unrestricted parent enumeration in the known 3D marked example produced exact C1 equality `30 → 44 → 44`; no odd parent. Separately the pinned upstream 3D checker passed C1/C2/C3 with propagation off, 44 admissible poses, 135 facet triples, 33 enclosures (15 live, 18 dead), no uniqueness/presence failure, no search-limit hit. The audit does not independently prove the entire upstream C2/C3 implementation.
2. **Negative model control:** the canonical 4D frame table produces a valid explicit odd parent translation `(0,1,1,1)`.
3. **Independent contact control:** explicit enumeration of the entire 256-tile depth-two patch for the canonical 4D table yielded the same 46-contact set as the queue recurrence, with direct cell geometry.
4. **Mutation controls:** altered final child-pair list, absent seed contacts, truncated proof without odd ending, and improper parent rotation were all rejected. The validator uses explicit failures, which remain enabled even when Python assertions are disabled.
5. **Coverage controls:** check every table is unique and parity/equivariance-valid; require all correct hard artifacts and no extra artifacts; recompute and match each hard table's stored P0 exactly; require complete stage counts.

### Reproduce and inspect

From the repository root with Python 3.10+ (no extra packages; tested on the interpreter recorded in the manifest):

```bash
python3 experiments/audit_cyclic_independent.py --workers 6
python3 experiments/audit_cyclic_independent.py --controls-only
python3 experiments/audit_singleton_relaxation.py --workers 6
```

- [Independent audit output](../evidence/independent-audit/audit.log)
- [Upstream 3D positive-control output](../evidence/independent-audit/upstream-3d-control.log)
- [Pinned revision and SHA-256 artifact manifest](../evidence/independent-audit/manifest.json)
- Earlier [identity-diagonal](../evidence/diagonal-study/short-certificates.jsonl), [identity-cyclic](../evidence/cyclic-study/short-certificates.jsonl), and [half-turn](../evidence/halfturn-study/short-certificates.jsonl) hard-case certificates.

## 5. A precise relaxation beyond full cyclic equivariance

Do **not** jump immediately to all 12^15 assignments, nor to arbitrary random samples. Preserve cyclic equivariance on all other outer orbits; on the single-1 orbit relax it to equivariance only under the half-turn σ². Keep the original frames of the {e3,e1} pair, allow an independent odd coordinate permutation on e0, with the e2 frame determined by conjugation with σ². Require that e0 differ from its former full-cyclic value. Fix the translated center, maintain homochirality, full frame marking and lattice registration.

This changes exactly one half-turn orbit of two singleton children while preserving the rest of the candidate's structure. The resulting strict relaxation contains exactly `13,824 × 11 = 152,064` distinct tables: the unchanged e3 frame and other orbits uniquely recover the cyclic base; the altered e0 has 11 alternatives. This family sits inside the half-turn-equivariant model but strictly outside full cyclic equivariance. It is purposefully far smaller than the complete half-turn-equivariant family (191,102,976 tables) or the unrestricted fixed-center model.

**A tractable next test, already piloted:** use all 396 formerly inversion-resistant cyclic tables as bases; generate all 11 defects for each. The resulting 4,356 distinct relaxation tables were verified for proper parity, σ² equivariance and strict failure of σ equivariance. Run the independent inversion filter on each, not random samples.

| Base branch | Level 2 eliminated | Level 3 eliminated | Inconclusive after full inversion test | Total |
|---|---:|---:|---:|---:|
| Identity | 1,884 | 188 | 128 | 2,200 |
| Half-turn | 1,840 | 188 | 128 | 2,156 |
| **Total** | **3,724** | **376** | **256** | **4,356** |

All 4,100 rejections are supported by direct contact chains. The remaining 256 are saved as explicit assignments for the next finite benchmark. This is exact for the targeted pilot, not an estimate of rejection rates in the complete 152,064-table relaxation. The pilot ran in about 3.6 seconds on six workers.

[Relaxation implementation](../experiments/audit_singleton_relaxation.py), [pilot log](../evidence/independent-audit/singleton-pilot.log), [256 inconclusive assignments](../evidence/independent-audit/singleton-pilot-survivors.jsonl).

**Next experiment:** apply the diagonal and signed-cyclic restricted-closure filters to the 256, save all resulting proof chains, and test any remaining candidates by complete coarsening with all proper frames. A candidate passing C1 exactly must still pass C2, C3, and the existence and symmetry arguments; a timeout is unresolved, and a survivor of a restricted filter is not a tiling. If no candidate passes C1, use the hard cases to generalize constraints before scaling to all 152,064. No novelty claim without a separate literature comparison.

## Caveats and claim boundary

This is an independent *computational* audit of a finite rational/integer model and a short logic implication. It is not a Lean or formally verified proof of the checker, a proof of correctness of every part of the upstream preprint, evidence of a physical unmarked polyhedral realization, or a proof about unrestricted Euclidean isometries. It does not establish novelty. The checker and audited inputs are supplied for third-party reproduction and criticism.
