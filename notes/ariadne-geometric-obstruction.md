# ARIADNE geometric realization: a bounded obstruction and change of direction

**Checkpoint: 27 December 2026.** The [marked registered F129 theorem](../lean/F129/FINAL-THEOREM.md) remains complete and independently clean-replayed in Lean. The geometry phase is now **paused**. We found a periodic arrangement that defeats natural local modifications of the chair while retaining the exact F129 hierarchy. This does not prove that all geometric realizations of F129 are impossible, nor refute the marked theorem.

## 1. Independent panel profiles

The 15-cell four-dimensional chair has 64 exposed unit 3-panels. For independent single-valued complementary height profiles, a full panel contact from the original rules requires `h_i(u) = -h_j(A^{-1}u)` for the associated signed tangent permutation A. The sign/permutation identity closure on a free generic orbit of tangent points forces 12,240 panel triples and 1,896 registered touching poses, even when imposing only the 80 actual substitution-generated contacts (not the entire allowed 129). These are exact identities, not sampled approximate shape matches. The same procedure reproduces exactly the 44 accepted contacts of the successful 3D Chair44 control.

Of the enlarged 1,896 poses, 470 occur in infinite arrangements by coordinate conjugation and root reversal; 672 others are excluded by exact first/two-root coverage certificates, leaving a sound relaxed language L1 of 1,224 poses. Another round found no additional exclusions. This pruning is auxiliary: the decisive negative result below is an explicit periodic arrangement, not failure to find one.

The relaxed language consists of 102 geometric support contacts, each with all 12 proper internal frame labels. Independent geometry and checked RUP certificates show that complete first shells still force a unique compatible geometric parent, and a finite exact support comparison (181 centre/role cases, 2,896 comparisons) proves all 16 children are present. Yet all 3,354 distinct geometric parent interfaces pass the child-contact test; only 102 of their halved interfaces remain in L1. The hierarchy stops being forced after one level.

## 2. Explicit infinite periodic counterexample

Define f(x) = x₀ + 2x₁ + 4x₂ + 8x₃ mod 15. The bare chair tiles by translations in ker(f), because its 15 unit cells represent distinct residues. Double this arrangement and subdivide every doubled chair according to the original F129 child table.

The period lattice is 2 ker(f) with generators (30,0,0,0), (-4,2,0,0), (-8,0,2,0), (-16,0,0,2). The fundamental quotient has 240 unit cells. Direct cell ownership checks exactly one owner for each quotient cell and all 976 directed exposed unit-panel incidences (152 distinct directed tile contacts). All contacts lie in L1 and therefore in the forced panel language L. The same arrangement has 37 distinct contacts forbidden by original F129, so it is **not** a counterexample to the marked theorem.

Any independent complementary panel relief construction preserving the actual hierarchy contacts, with the usual confinement and matching assumptions, therefore admits the periodic arrangement. It cannot force aperiodicity.

## 3. A stronger obstruction for small coupled deformations

We considered arbitrary local material redistribution around a grid vertex. First compute the exact vertex-star orbit language of repeated F129 inflations, including partial stars: for a fine vertex w=2v+b with b ∈ {-1,0,1}⁴, all incident fine cells descend from coarse cells incident to v. The 81 offset choices are invariant under proper signed permutations. These facts justify exhaustion of the finite closure up to proper rotations.

The closure has 2,693 types (1,848 complete). A separate direct cell-owner replay checked 46,529 complete vertices in a level-three patch of 4,096 chairs. The periodic quotient has 228 star types, 149 absent from the generated hierarchy. Absence alone is not enough to design a key.

For each complete hierarchical star, the occupancy indicators of a shape at a given point sum to one. Use a free orbit of a generic point under the 192 proper signed permutations to express all such identities in terms of the local vertex and point-frame variables. Subtract the original bare-carrier assignment, so the equations become homogeneous. Exact fraction-free integer elimination yields:

| Quantity | Value |
|---|---:|
| Occupation variables | 15,360 |
| Hierarchy rows | 320,604 |
| Exact rank | 15,240 |
| Periodic rows | 43,680 |
| Periodic rows outside the hierarchy row span | **0** |

Thus all periodic exact-cover identities are implied. For a nongeneric point, specialize variables identified by its stabilizer. The identities are exact over the rationals; no floating point calculation is used. A separate simpler octant model also has zero residual periodic rows, and an incomplete-premise control does not force the periodic rows.

**Conditional geometric consequence.** Suppose a regular closed polyhedral tile S lies within the closed half-unit L∞ neighborhood of the bare chair and that replacing the chairs in the **exact fixed nested F129 placement hierarchy** by copies of S gives a tiling. A point in the interior of a half-unit cube centered at lattice vertex v can belong only to a tile whose bare carrier touches v: any other bare carrier is more than half a unit away in at least one coordinate. Its possible occupancies are therefore determined by the bare vertex star. Every complete generated hierarchy star appears in the nested hierarchy up to a global proper rotation. At almost every point, the hierarchy imposes the corresponding occupancy-sum identities; the exact span calculation implies the periodic sums too. Local finiteness and closedness give full coverage, while the absence of positive-measure overlap excludes overlap of interiors. Consequently the same periodic placement family also tiles with S.

This rules out small coupled panel/vertex deformations under these specific assumptions. The result is a reproducible exact computational and mathematical argument, **not yet formalized in Lean or independently reviewed**. It does not cover larger deformations, changed placement hierarchies, or general 4D shapes.

## 4. Reproduce the decisive results

Run from the repository root using Python 3; the exact row-span and direct geometry checks require only the standard library. The optional octant MILP pilot uses NumPy and SciPy; it is not needed for the exact negative result.

```sh
python3 -B experiments/ariadne_panel_keys.py evidence/ariadne-panel-key-pilot
python3 -B experiments/ariadne_relaxation_orbits.py evidence/ariadne-panel-key-pilot/relaxation-orbits.json
python3 -B experiments/ariadne_relaxed_periodic_witness.py
python3 -B experiments/ariadne_vertex_star_closure.py
python3 -B experiments/verify_ariadne_vertex_stars.py
python3 -B experiments/ariadne_vertex_row_span.py
python3 -B experiments/ariadne_vertex_generic_span.py
python3 -B experiments/ariadne_geometric_presence.py
python3 -B experiments/ariadne_geometric_coarsening.py
```

The [evidence directory](../evidence/ariadne-panel-key-pilot/) retains checked inputs, exact periodic witness, vertex-star closure and span receipts, and saved local coverage certificates. To replay the geometric-parent U certificates, generate CNFs with `ariadne_unmarked_parent_test.py` into a scratch directory, decompress the two `unmarked-parent/geom-*.lrat.gz` into it, and run `verify_ariadne_unmarked_parent.py` with that directory and an output JSON path. Local pruning proofs are supplemental, not logically necessary for the vertex-span no-go once the periodic arrangement and hierarchical star closure are verified.

## 5. Next direction

We are pausing direct F129 relief design, not retracting the marked aperiodicity theorem. A geometry-first or jointly designed carrier and matching system may avoid the obstruction. In particular, Conor Grogan's separate [JACKIE keyed product](https://github.com/jconorgrogan/palomar-chair-verification) is a useful comparison. The author's updated October 22 manuscript and [verification status](https://github.com/jconorgrogan/palomar-chair-verification/blob/main/verification/ALL_DIMENSIONS_STATUS_2026-10-20.md) state that the previous parent-occurrence premise is supplied internally and the full Lean solution compiled; additional external verification timed out and has not completed. We have begun a separate targeted independent replay from pinned source commit [048bb24](https://github.com/jconorgrogan/palomar-chair-verification/tree/048bb245b60abce79f1a2d0c82336ff8508ec752), focusing on the exact 4D body and unconditional aperiodicity. No successful independent result is claimed yet.

There is no claim of novelty or priority for either project here.
