> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# What independent panel surfaces would force

Checkpoint (original workspace: `../CHECKPOINT.md`) · [51 KB offline proof](../chair-panel-paths-v1.zip) · [Digest](../chair-panel-paths-v1.zip) · Proof and instructions (original workspace: `../runs/panelRelease/README.md`) · Clean replay (original workspace: `../runs/panelRelease/run.log`) · Path reader (original workspace: `../scripts/check_panels.py`)

**A limited obstruction.** Suppose a physical design must admit all internal contacts of one prescribed 16-child patch and uses one independent rigid interface per unit panel. If flush matching is equality of the two interfaces in common coordinates, every external face of a particular periodic array is forced to match as well. If simultaneous face matches suffice for assembly, the design admits that array. I checked this separately for B563, F129 and F322. None of these arrays is legal under the corresponding full-frame marked rule.

This tests one direct reading of [Kamenetsky’s keys and locks, construction step 2](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.tex). The paper explicitly leaves physical realization open. The obstruction already uses registered copies, so an additional registration argument alone cannot remove it. This does **not** rule out a shape with interdependent faces, edge or corner constraints, interacting groups of tiles, or a different marked language. It leaves open a physical monotile.

## The assumption that does the work

Use the centre of the coincident unit faces as local origin and an ordered orthonormal frame with first coordinate normal to them. For a flush interface given as a height function, compare signed heights in this same world coordinate, including the sign change for a facing panel. Equality is transitive. Each interface is fixed by the local panel and the transformed tile frame. A permitted contact therefore identifies two such states. This also describes any matching mechanism that factors through equality of fixed states per oriented panel. It does **not** describe an arbitrary table of allowed partners.

For the physical assembly claim one also needs sufficiency of simultaneous matches. This holds, for example, for signed graph changes made inside disjoint collars, supported away from the boundaries of the unit panels with height smaller than that margin. Each collar is filled exactly once because the two boundary graphs agree. Adjacent collars do not interact. Without that assumption the certificates still show forced equality of individual states, with no conclusion about assembly.

## A periodic witness

Let D be the kernel modulo 15 of the weights (1,2,4,8) on integer four-vectors. Put the same marked one-step patch S at every translation in 2D. Reduction modulo 2D keeps the four parities and the weighted residue of the componentwise floor quotient by two. The 15 binary words of the coarse chair have distinct residues. Thus the 240 cells of S are a full transversal. There are 16 chairs in that period domain. We make no minimality claim.

In S there are 512 directed unit-panel incidences between children and 512 directed incidences leaving S. Internal ones are prescribed. For every distinct exterior type the certificate supplies an odd path of equalities through actual internal contacts. A common proper signed rotation puts each link into comparison coordinates, with normal along either sign of the first axis. The checker reconstructs the local cells, individual outward normals, transforms and exact chamber occupants for every link. Equal local cells on the respective sides, local normal and relative frame identify identical requirements up to a common proper rotation and translation. It checks coverage of **all** occurrences.

| Table | Boundary types | Longest path | Directed poses in array | Absent from P₀ | Absent from P* |
|---|---:|---:|---:|---:|---:|
| B563 (original workspace: `../runs/pathProof/B563.json`) | 408 | 7 | 106 | 43 | 41 (original workspace: `../runs/pathProof/B563.unlicensed.json`) |
| F129 (original workspace: `../runs/pathProof/F129.json`) | 360 | 17 | 97 | 37 | 37 (original workspace: `../runs/pathProof/F129.unlicensed.json`) |
| F322 (original workspace: `../runs/pathProof/F322.json`) | 424 | 9 | 107 | 45 | 43 (original workspace: `../runs/pathProof/F322.unlicensed.json`) |

For instance the B array includes the signed row frame (−4,−3,1,−2) at point translation (0,2,0,2), outside B’s P*. These counts are per-table directed relative poses, neither label counts nor distinct infinite tilings. A complete oriented panel triple fixes its translation, so requiring all the forced equalities also forces an unlicensed triple here. The marked theorem is unaffected. The [3,840-cell lower bound](period.md) assumes the initial contact language, violated by this array.

## Controls and replay

The clean extraction (original workspace: `../runs/panelRelease/run.log`) checked the embedded tables against the read-only snapshots and reran both commands. The independent reader rebuilds all occupations using doubled cell centres and checks handedness by cycles. It rejects a missing request, zero direction, improper common rotation, missing link and incorrect child ID for each table. The optional second command regenerates the exact paths with a graph search and independently computes P₀, P* and every contact of the periodic array from geometry. The 3D comparison (original workspace: `../runs/panelPaths/run.log`) leaves 60 of 192 directed incidences unlinked in the analogous one-step array. The method need not produce a spurious period in 3D. The full-frame equality computation (original workspace: `../runs/relief/surface4.tsv`) uses the larger seed P₀ instead of just siblings and provides a separate diagnostic. Neither comparison tests all labelled tables.

~~~sh
unzip chair-panel-paths-v1.zip
cd chair-panel-paths-v1
python3 -B check_panels.py
python3 -B panel_compare.py
~~~

The first command after extraction needs only Python 3.10 or newer. The optional comparison needs C++20. The archive SHA-256 is `fd33f6445424562348e2b2f765bd39323be206a31ee86e02314f372da1d56d76`. To rerun in this workspace use the replay runner (original workspace: `../REPRODUCE.md`) and recipe `panelRelease initial myPanelReplay`.
