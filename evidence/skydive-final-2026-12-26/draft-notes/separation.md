> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# A hierarchy without C1

Research index (original workspace: `../README.md`) · P’s proof (original workspace: `../pins/relief/P/SEPARATION.md`) · Exact F1010 table (original workspace: `../pins/relief/P/results/F1010.json`) · Independent run (original workspace: `../runs/separate/run.log`) · Code (original workspace: `../scripts/separate.py`) · Computed sets (original workspace: `../runs/separate/edit.json`) · All deletion cells and forcing chain (original workspace: `../runs/separate/chain.json`)

**C1 is a sufficient part of one proof strategy. Failure need not preclude a unique hierarchy.** This example changes F129’s unsigned entry at 1010 from 0312 to 0123. Its separate low-bit-first code is 00305068417b860. In the full-frame registered model it has no C1 solution containing its seed. Nevertheless the seed rule admits whole tilings and forces the prescribed marked hierarchy in every one. This is a separate table. No C3 conclusion is used.

## The obstruction inside the finite test

Use [point coordinates and the directed crossing operator](logic.md). In these coordinates P’s displacement z for a unit pair with frame g and point translation t is t + g1 − 1. For a doubled pair subtract twice the corresponding correction when converting back. Define X(p) to be the full crossing list for the doubled unit pose δp. Direct geometry gives the following inclusions and sizes.

| Set | Definition for this table | Size |
|---|---|---:|
| P₀ | All finite substitution contacts | 92 |
| A | Unit touching poses p with X(p) contained in P₀ | 165 |
| Q | Unit touching poses p with X(p) contained in A | 390 |

Here every member of A has uniform parity of centre displacement. This was checked, so restricting A to pure contacts as in P’s general test makes no difference. The first two coarsenings admit no offset. At Q there are 361 offsets.

An explicit implication rules out **any** C1 set containing P₀. Set a = (−I,(2,2,2,0)) and p = (−I,(1,1,1,0)). X(a) consists of five actual P₀ contacts, so C1 would force a. X(p) consists only of a, so it would force p. Now take the genuine **doubled-chair** contact q = (−I,(1,1,1,0)) without doubling the translation of p. Its entire crossing list consists of p, hence it would be admitted with an odd component. This is impossible under C1. I verified all three interfaces by the cells of both 16-child patches. The five zero-point-translation poses at the bottom of this chain are checked members of P₀. This reasoning never assumes that an arbitrary zero-translation pose is legal.

## Why whole tilings still work

1. **Prune by actual occupancy.** For every p in Q outside A, normalize the first chair to identity. There is a cell x exterior to both chairs, one face step from each. Its actual owner t would have to satisfy t in Q and p⁻¹t in Q simultaneously and occupy x. I rebuilt both lists in absolute coordinates for all 225 poses. Each intersection is empty. The lists and their sizes agree with P’s evidence. This deletes all 225 in one round, so every whole Q tiling already obeys A.
2. **Recognize the groups.** A has only all-even and all-odd displacements. The [two-grid proof](period.md) forces one complete parity grid and a complementary sparse grid. Each sparse site is the centre with its 15 inward children. The 30 all-odd relative poses in A agree exactly with the prescribed centre-to-outer poses and their inverses. An incoming child is at a direction other than the centre’s missing direction. The reversed list is in that missing direction. Thus the sparse tile’s full frame fixes the parent and all 15 child marks. No alternate centre or marks are possible. The centres have a common parity, and the parent point anchors differ from the centres by twice a signed all-ones vector.
3. **Deflate and repeat.** Align the phase before halving. Every adjacent pair of actual groups gives a genuine unit parent pair p with X(p) in A, so p is in Q. Pruning again makes the whole parent tiling an A tiling. Its original child contacts were therefore siblings or in X(A), both in P₀. The inclusions of the three whole tiling spaces are equalities. This step uses actual aligned groups and never infers a grouping from local coarsening alone.
4. **Nonvacuity and periods.** H is identity. The [alternating central and outer-origin embeddings](logic.md) exhaust space and embed every finite patch. Uniqueness at every level makes every marked translation period divisible by every power of two. It must vanish. The same finite linear-part bound applies. This conclusion uses full marks and lattice registration, with no assertion about manufacturing a physical shape.

## Controls and limits

Comparison on earlier tables (original workspace: `../runs/separate/combined.json`). This sufficient check also succeeds for B563 and F129 and for 20 of the 22 representatives of the 528-label slice, which include B. R018 and R022 each have two excess poses after this deletion test. F322 has 60 all-odd poses, so the 30-pose condition fails. These are inconclusive cases for this argument. The [separate U and Pr checks](slice.md) and [rotating table proof](322.md) cover them.

~~~sh
python3.12 -B scripts/replay.py separate relief mySeparation
~~~
