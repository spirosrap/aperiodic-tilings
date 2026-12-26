> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# Common singletons, the one-edit component and C3

Working index (original workspace: `../README.md`) · L’s geometric argument (original workspace: `../pins/sealed/L/PROOF.md`) · B’s 38 representatives (original workspace: `../pins/initial/B/evidence/representatives.txt`) · Explicit 528 labelled tables (original workspace: `../runs/slice/positive.labels`) · All enclosure checks (original workspace: `../runs/allcovers/covers.tsv`)

**Exactly 528 labelled tables pass C1 in the original slice.** The separate C2 checks and the additional U and Pr calculation below work for all of those same tables, under the full signed-frame lattice assumptions. This supplies no extra labelled positives beyond the 528. In particular the 129-pose table has different singleton words and belongs to a different orbit.

## Which tables were decided

The principal slice has outer 0000 = 0123 and the four weight-one rows all equal to a single transposition, chosen from 0132, 0213, 0321, 1023, 2103, 3120. The remaining six weight-two and four weight-three rows are independent and parity-correct. This gives 6 × 12¹⁰. The centre remains a translate in all rows below. The following three domains are disjoint.

| Low-frame conditions | Labelled tables | Saturation proof | Eight contacts proof | Full cases left | C1 pass |
|---|---:|---:|---:|---:|---:|
| Original slice | 371,504,185,344 | 200,125,860,660 | 171,378,323,772 | 912 | 528 |
| Other choices with one even 0000 and all singletons the same odd word | 8,544,596,262,912 | 8,194,646,501,136 | 349,949,761,200 | 576 | 0 |
| Identity 0000, exactly three singleton words one common transposition, fourth any different odd word | 16,346,184,155,136 | 14,916,164,931,216 | 1,430,019,223,920 | 0 | 0 |

For all common singletons together the domain is 8,916,100,448,256 with the same 528 positives. The one-change domain fixes the low-frame condition just stated. It is different from changing an arbitrary frame of one specific table. The wider majority audit is reported below. The three-cycle study has its own branch and equality checks.

## Why the discarded branches really fail

Geometric table generator (original workspace: `../pins/checkC/L/src/geometry.py`) · independent branch verifier (original workspace: `../pins/checkC/L/src/check.cpp`) · regenerated geometry (original workspace: `../runs/slice/geometry.json`) · clean replay (original workspace: `../runs/slice/run.log`) · crosswalk (original workspace: `../scripts/slice.py`) · joined populations (original workspace: `../runs/slice/summary.json`).

There are 86 directed internal contacts between the 16 children, 56 between outer ones. The branch checker grows a **subset** of the genuine finite language. A proved outer contact feeds the doubled-parent interface. Certain centre-to-outer-zero contacts supply an additional path through the outer zero and a weight-three child. The generator checks 576 provenances for these steps. The restricted search admits a zero pose only from real projected contacts, then expands from reached poses and their inverses. It never starts with a self-supporting cycle. Ignoring paths can only reduce the exclusion power.

A saturation leaf has proved all 48 proper zero states. The eight requirements of a chosen upper interface are then present for every remaining completion. A specific face leaf requires all eight pairs with their endpoints assigned and their actual poses proved. The three-scale argument (original workspace: `search.md`) forces an offset. Missing one seed does not certify success. In the base replay each internal node splits one remaining word into exactly 12 children. The residual tag is accepted only at depth ten. The decoder checks complete traversal and EOF. Truncated and excess-byte streams both failed. Our crosswalk independently enumerated labelled root images and checked the leaf weights 12^(10−depth), disjointness, exact prefix coverage and every residual table.

For the original slice the 912 labels occupy 38 orbits of size 24. New cell enumeration (original workspace: `../runs/atlas3/classification.tsv`) gives 22 positive and 16 negative orbits. All 114 stage digests and the stored pose sets match. The 1,488 residuals for the union with the other common choices reduce to 65 orbits, including four smaller negative orbits of size six. B’s tighter later filter keeps only 936 of those 1,488. The 552 it removed were all direct negatives. Neither the size of the residual set nor the number of representatives is a solution count. No zero-only equivalence is needed for these decisions.

## An independent U and Pr check on the 22 positives

Full first-cover traversal and exact tests (original workspace: `../scripts/covers.cpp`) · batch (original workspace: `../scripts/allcovers.cpp`) · actual set join (original workspace: `../scripts/allcovers.py`) · log (original workspace: `../runs/allcovers/run.log`) · per-table counts (original workspace: `../runs/allcovers/covers.tsv`) · summary (original workspace: `../runs/allcovers/summary.json`).

For each representative the input was our directly generated terminal P* and the table. I enumerated all first covers, including zero-parent ones. Each was tested against every forced marked parent. As in the [B/F proof](shells.md), an enclosure of the actual socket occupant is necessary for any live row. Every compatible enclosure of that occupant must contain the exact reverse pose of T. I checked them all by transporting the first catalogue. With a central role, the actual centre is T and all siblings were checked directly. For every other compatible parent, the script checks that its centre is the observed occupant, and tests every compatible E′. Zero-parent rows never admitted a compatible enclosure at that occupant. These are **sufficient** conditions for C3. A failed test would need more investigation.

| Unit counted across 22 representatives, unweighted | Count |
|---|---:|
| First enclosures | 35,740,339 |
| No compatible parent, necessarily dead | 21,381,853 |
| One compatible parent | 14,358,486 |
| Multiple compatible parents | 0 |
| Compatible central pairs, no live filter | 10,542,087 |
| Of these, T central | 27 |
| Exact marked child positions checked | 168,673,392 |
| Missing children in eligible pairs | 0 |

For example R036 has 225,291 rows with two central choices. Both must be tested. Some one-parent rows have no compatible central choice, hence cannot be live. The counts do not classify second shells for the other 21 representatives. Only after the tests did I compare K’s displacement and cover histograms (original workspace: `../pins/sealed/K/comparison/signatures.json`). They agree. K’s separate displacement argument (original workspace: `../pins/sealed/K/EXTENSION.md`) is unnecessary for our proof.

Simultaneous coordinate permutation conjugates all signed frames, permutes words and translations and preserves every membership, actual placement, patch, parent and shell condition. The orbit join reproduces exactly the explicit 528 positive labels. All have identity outer zero. The [existence and symmetry argument](logic.md) thus applies to those same labels. The 22 labelled-frame orbits are not asserted to give 22 distinct tiling spaces up to all possible equivalences.

## I’s neighbourhood

Original comparison (original workspace: `../runs/atlas3/comparisons.json`) · component verification (original workspace: `../runs/component/run.log`) · graph (original workspace: `../runs/component/graph.json`) · box coordinates (original workspace: `../runs/component/parameter.json`) · deduplicated counts (original workspace: `../runs/component/summary.json`) · I’s original offline explorer (original workspace: `../pins/checkC/I/explore.html`).

The radius-one Hamming ball includes the centre B and 15 × 11 single edits of parity-correct outer words. Six pass at indices 0, 36, 41, 44, 62 and 119, with 160 failures. Their coordinate images give 144 positives among 3,984 labels. These are **144 of the same 528**.

The full connected one-edit component of B in the C1 graph has 22 vertices and 41 edges, three bridges and diameter seven. The neighbourhood check covers all 165 possible edits of each vertex. Every one of 3,258 distinct exterior neighbours fails by an explicit offset derivation. The six weight-two projections span a 128-table product, including 106 negatives. Of those, 92 also lie on the boundary. This leaves 3,316 distinct negative tables for one component plus its box. After the 24 coordinate transports the positive components have minimum mutual distance two. We compared actual frame tuples to deduplicate overlapping neighbourhoods. The labelled union has 79,056 tables, including 78,528 negatives. Of the union, 50,016 fall in the narrow slice, 55,824 in its larger common domain and the other 23,232 in the one-change domain. This entire calculation is nested inside the domains above.

## Replay

Use the integrated directory and new names. The join scripts read the recorded atlas and slice outputs as documented in the recipes.

```sh
python3.12 -B scripts/replay.py atlas initial againAtlas
python3.12 -B scripts/replay.py slice checkC againSlice
python3.12 -B scripts/replay.py component checkC againComponent
python3.12 -B scripts/replay.py allcovers reset againAllCovers
```

## Majority extension

L’s proof reader (original workspace: `../pins/proofs/L/src/quick.py`) · Data and denominator (original workspace: `../pins/proofs/L/results/majority.json`) · Fresh replay (original workspace: `../runs/checkL/run.log`)

Allow all twelve even choices at 0000 and all twelve choices for a common odd word occupying at least three singleton positions. Either there is no exception, or choose its position and one of the other eleven words. The majority is unique. Hence 12 × 12 × (1+4×11) = 6,480 labelled low tuples, or **401,224,520,171,520** tables. Their 276 low orbits partition into 1 narrow, 12 one-change, 9 other-common and 254 additional orbits. L’s checker rebuilt all four sets, verified the 12-way proofs and exact residuals and the same **528 passing labels**. The added 254 low orbits required 1,494,362 proof nodes and left no residual. All common and earlier one-change labels are already included. This is a replay of L’s proof implementation under the assumptions above. The larger all-three-cycle test is independent of this extension and overlaps it.

The weighted overlap ledger (original workspace: `../runs/weightedLabels/overlaps.json`) leaves 11,355,667,120,878 majority labels outside O’s endpoint test. The expanded A domain contributes 926,842 outside that test, of which 53,210 are in the majority set. The complement after these three specified checks is **262,714,820,880,886** labels. It is not the claimed remainder of later broad searches.

~~~sh
python3.12 -B scripts/replay.py checkL proofs myMajority
~~~
