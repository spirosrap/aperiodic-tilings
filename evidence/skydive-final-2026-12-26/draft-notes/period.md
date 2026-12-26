> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# Periods and fixed-radius tests

Working index (original workspace: `../README.md`) · D’s proof (original workspace: `../pins/extensions/D/recognition.md`) · P’s quotient (original workspace: `../pins/extensions/P/PERIODIC.md`) · My independent construction (original workspace: `../scripts/period.py`) · Numerical results (original workspace: `../runs/periodicDP/checks.json`) · D’s local replay (original workspace: `../runs/Dlate/run.log`) · P’s replay (original workspace: `../runs/torus/run.log`)

**Two different statements survive review.** First, a full-rank translation lattice of a registered tiling obeying the initial substitution rule P₀ has index divisible by 3,840 for every allowed table. The canonical example attains 3,840. Second, for the canonical table and its existing markings, every fixed translation-invariant local test accepting its hierarchy also accepts a periodic example. The example can depend on the radius. The second result requires a hypothesis on the table and the accepted observations. Neither result counts passing labels.

## Why 3,840 is sharp

Write z=t+g1 for the inside corner and a=g1 for the missing direction, using 1 for the all-ones vector. On forgetting the permutations, normalize the first chair to z=0, a=1. A second chair has missing direction r and inside corner d. Let Ω be all 3,354 bare touching pairs and K those 158 with d all even or all odd. Let Fᵢ=1−2eᵢ and G consist of two families

* d=1 or −r, with r≠−1.
* d=±2eᵢ and r=±Fᵢ, signs chosen independently.

G has 46 members. In this paragraph 2 means doubling the **displacement** only. The direct atlas (original workspace: `../scripts/structure.cpp`) checked Σ(G)=2K and Σ(K)=2Ω on all 519,912 proper marked parent placements (original workspace: `../runs/structure/run.log`), including every offset. Proper lifts suffice for every bare direction. Child geometry is independent of the choice of lift. Relabelling either frame preserves the tests. Siblings and cross-children of G project into G, so P₀ projects into G for every table. This guarantees alignment through the first two rounds only.

The missing implication is **existence of an actual grouping**. I checked the following argument in D §4 (original workspace: `../pins/extensions/D/recognition.md`).

1. The panel graph is connected by the connected cell grid. A K tiling therefore has all centres on two complementary parity grids after a common translation. Each unit cell is an edge between one potential owner from each grid. Each present site omits exactly one edge cell, pointing to its other endpoint. Two present endpoints require exactly one omission. An absent site forces all sixteen neighbours present. Two present sites cannot have three common present neighbours. Six edges would require six omissions by just five chairs.
2. There must be an absent site. Its neighbours include an axial pair at distance two. For each transverse shift by ±2eⱼ the original pair and shifted pair share four opposite neighbours. At most two of these are occupied, so some vacancy forces both shifted sites occupied. Iteration fills all transverse shifts. Use a transverse axial pair there to fill the original direction too. This yields one full grid. In the other grid two sites at axial distance two cannot both be present.
3. Every sparse site is central. Of its sixteen dense neighbours exactly fifteen omit their common cell, giving the required fifteen surrounding children. Every dense site points to just one such centre. It cannot itself be central since its required sparse neighbours would contain an axial pair. These forced groups partition the tiling equivariantly. Subtract their common phase and halve. The Σ identities give two such **geometric** steps from G. Marked recognizability at every scale would require more.
4. Any period preserves both partitions. It is integral since it moves inside corners to inside corners. Two deflations send p to the registered period p/4. For a full-rank period lattice Λ, the quotient by Λ/4 has 15 cells per coarse chair orbit. No nonzero translation stabilizes a finite chair. Thus the original index is divisible by 4⁴·15 = **3,840**. This is a covolume statement. It gives no minimum length for an individual period, no existence of a period for an arbitrary table and no bound deduced here just from an enlarged P* rule.

## Two modular seeds and the negative controls

For D take f(x)=x₀+2x₁+4x₂+8x₃ mod 15 and L=ker f. Put identity chairs at point translations L. The fifteen occupied binary cells have distinct residues, so this is an exact tiling B₀. The canonical table uses the identity on even words and swaps coordinates 0,1 on odd words, before the output signs. Set T=S²(B₀), where S substitutes at scale two. P uses reversed weights and places **centres** in its kernel. The shift by 1 is itself in either kernel. The two choices give distinct comparisons when marks are changed.

My modular owner computation (original workspace: `../runs/periodicDP/run.log`) uses the four residues mod 4 and f of the four floor quotients to locate the owner, restoring the period shift before testing a panel. For each convention it finds 3,840 cells, 256 chairs, 16,384 directed panel contacts, 4,096 wrapping panels, 2,432 ordered lifted neighbour pairs and exactly the 46 P₀ poses. All 46 also occur internally. The seed and its first inflation have 24 and 18 forbidden types. Changing a single full orientation by a proper three-cycle in the quotient keeps all cells and creates 128 forbidden directed panels. Testing all 18 possible translations that send a chosen marked tile to the same frame leaves only the zero residue.

A complete group has a central descendant with exactly its missing direction and inside corner. Test every actual centre/sign residue, requiring all fifteen outer subgroups at the prescribed lifted sites at each stage. The recursion across the boundary (original workspace: `../pins/extensions/P/results/periodic/no-third.json`) gives **256 → 16 → 1 → 0**. This rules out even one complete third-level geometric group, without aligning a proposed partition or assuming it periodic. A whole hierarchical tiling with those 46 contacts can also exist. A list of contacts cannot distinguish the two.

| Comparison with the candidate’s P* | Fixed canonical marks, rejected types / 46 | Own two inflations, rejected types / observed | Rejected panels with own marks, D / P |
|---|---:|---:|---:|
| B | 28 | 10 / 111 | 1,280 / 1,232 |
| F | 30 | 27 / 107 | 2,368 / 2,208 |

These variations arise from the weight order. Both fail for both tables. The periodic example therefore supplies no counterexample to the [B and F marked results](logic.md).

## Locality and preservation at every inflation

Set s=2ᵐ, Tₘ=Sᵐ(T). Substitution partitions each doubled support. A new panel crossing different parents implies an actual coarse panel by positive three-dimensional intersection on the common grid. The fixed-point definition of P₀ preserves legality. A translation by u becomes one by 2u. The unique geometric grouping of each actual image gives the reverse implication by division, through all m+2 levels to the seed. The **full** period group is 4sL and its index is 15(4s)⁴. There is no extra level after the uniformly oriented seed.

The searched map (original workspace: `../pins/extensions/D/results/windows.tsv`) and formula map (original workspace: `../pins/extensions/D/results/formula.tsv`) cover the same 3,840 vertex residues. Each records a target in a single S³(C). My reconstruction got 1,664 periodic star arrays among 2,493 distinct arrays at 46,529 interior reference vertices. For each map it matched all 61,440 incident cell labels and their 983,040 child cell labels by the same full-pose subdivision, caching identical local states. D’s own replay also tests actual coordinates. The maps choose different targets 2,111 times. Flipping the first low coordinate bit before target lookup failed at all 3,840 rows in each map.

Each full label at a cell recovers its complete chair. The sixteen closed cells incident at a vertex v cover the open unit box there. Every chair meeting that box owns at least one such cell. For any real centre x choose v nearest x/s coordinatewise. If s>2R, the closed max-norm radius-R box at x lies strictly inside the scaled block. The matched star at w therefore realizes precisely the same whole chair poses translated by s(w−v) inside Sᵐ⁺³(C), including boundary touches. For strict containment of the whole supports one can use s>2(R+2). This proves **for every finite R there is an m working at every x**. It also covers Euclidean balls. The accepted hierarchy must contain the canonical supertiles at arbitrarily high levels, in the relevant orientation, or allow their rotated comparisons. No inference applies to absolute-coordinate tests, new state labels, unbounded inspections, or unrestricted physical shapes.

### Checking the sharper threshold

D’s block proof (original workspace: `../pins/extensions/D/sharp.md`) gives the exact condition R<2s−1 for all complete-pose observations of this specific Tₘ to have a finite canonical occurrence. I checked its induction and endpoint separately.

* Reduce x by a period into 16s,24s)⁴ using the binary representative of f(floor(x/(4s))). Compare B₀ with Q=S³(C) after one inflation over the 1,296 cells with coordinates 7 to 12. The [checked list (original workspace: `../pins/extensions/D/results/halfcells.tsv`) has equal centres everywhere, with 910 unequal frames. A disagreement has some centre coordinate 7 or 13. For the canonical group there is one frame per sign. This uses the generated group, since the centre and outer zero coincide in rotation and the missing sign first appears in products.
* For all 240 admissible full-frame cell labels, only the subcell facing the centre retains a disagreement between owners at a common centre. The other fifteen labels depend only on that cell and centre. Iteration leaves a single different cell per discrepant half-cell, with lower corner 2s z+(c−z) for earlier cell c and centre z. A coordinate is 14s or 26s−1. Its closed cell lies at least 2s−1 away from the reduced box. All cells meeting the observation below this threshold therefore match inside Sᵐ⁺⁵(C).
* At equality the two centres s(2,6,6,6) and s(2,10,6,6) are consecutive with incompatible facing transverse signs (−,+,+) and (+,−,−). Direct lookup verified the base pair and empty intervening line. Central inflation preserves the gap and the signs. An outer centre is odd in all axes and cannot intervene on the doubled line. In a finite canonical patch the facing signs of consecutive centres must agree by the line lemma (original workspace: `../pins/extensions/D/relay.md`). Central lines descend. Outer lines arise from consecutive cells in one row of a dilated chair, an interval or empty, and satisfy G. At the midpoint closed radius 2s−1 touches both endpoint chairs and would reveal any intervening centre. This excludes **every** other finite occurrence, even after a common signed axis change.

A limited extension (original workspace: `../pins/extensions/D/regular.md`) uses the subgroup generated by the child frames. If the stabilizer of 1 is trivial, the action has 16 signs and one frame per sign. Indeed its orbit has at least 15 elements, divides 192 and has at most 16 elements. Relabelling each canonical absolute sign by this unique frame commutes with substitution of supports and directions and preserves comparison by translation. A nontrivial stabilizer alone settles nothing. D’s extra straight-through data (original workspace: `../pins/extensions/D/relay.md`) changes the alphabet and can remember information lost by fixed inspection.

## Reproduce

From the integration directory, use fresh output names.

~~~sh
python3.12 -B scripts/replay.py structure checkC myBare
python3.12 -B scripts/replay.py torus extensions myTorus
python3.12 -B scripts/replay.py period extensions myOwners
python3.12 -B scripts/replay.py finalD extensions myD
~~~

The independent owner recipe reads the regenerated point-pose languages in atlas3 (original workspace: `../runs/atlas3/run.log`). It compares the two witnesses in their own coordinate conventions. D’s source comparison (original workspace: `../pins/extensions/D/sources.md`) distinguishes the geometric claims in the [1999 article](https://doi.org/10.1006/eujc.1998.0282) from the marked assumptions used here.
