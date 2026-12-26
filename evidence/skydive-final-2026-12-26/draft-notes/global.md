> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# Which first enclosures really occur?

Working index (original workspace: `../README.md`) · [Marked hierarchy proof](logic.md) · [H’s later package](../../skydive-checkpoint-2026-12-26/chair-global-proof.zip) · Clean replay against H’s archived rows (original workspace: `../runs/collarsH/run.log`) · [Independent construction](review-f129/scripts/globe.cpp) · [Results](review-f129/runs/globalExact/status.json)

**The four counts in each column below answer different questions about the same candidate.** A type is a set of marked panel neighbours relative to a distinguished chair, in its own frame. No further coordinate symmetry is divided out.

| Test | B, 563 poses | F, 129 poses |
|---|---:|---:|
| First neighbourhood is a complete legal P* cover | 988,262 | 37,864 |
| It admits a shared second shell | 86,408 | 2,810 |
| It occurs in some whole admitted marked tiling | **14,690** | **844** |
| It occurs complete inside a single finite substitution patch | **8,834** | **366** |
| Live but absent from every whole tiling | 71,718 | 1,966 |
| Global, requires more than one infinite chain of ancestors | 5,856 | 478 |

The last two rows are differences. No count measures new frame tables. These are consequences of the [separate global argument](logic.md) and the checks below. H’s global evidence (original workspace: `../pins/extensions/U/ENCLOSURES.md`) concerns B. I implemented the upper and lower constructions separately, matched its entire B set with finite flags, then applied the method to F. The latter required an additional exclusion. Neither C1/C2 nor liveness by itself decides this question.

## Upper and lower sets

1. In a whole tiling each coarsened tiling uses only P₀, by the repeated descent argument from C1 and the actual parent partition. Generate all complete P₀ first covers. For a list E around a parent and a slot i, its child’s list fᵢ(E) consists of its touching siblings plus every touching child of every listed neighbour. In point coordinates the latter possibilities are aᵢ⁻¹ δ(p) aⱼ for p in E. Fine contact across two parents requires a coarse panel, so the formula misses no neighbour. Compute the union of all sixteen images and repeat. Every actual global list has an actual predecessor and survives every such step.
2. In a single finite supertile the same recursion starts with the empty list at the root. Retain incomplete lists too and close under the sixteen maps. This enumerates exactly the finite occurrences by induction on the slot path. A list is complete if its neighbours supply all exposed root panels. Partial lists cannot turn into new complete enclosures by deleting neighbours. Every complete finite occurrence extends by the alternating exhaustion in [the proof](logic.md).
3. For explicit infinite witnesses place sixteen roots at the same point anchor, one in each orthant. Each has a proper frame with prescribed output signs. Two roots touch by a panel exactly when their signs differ in one coordinate. Check every such relative pose against P₀. Keep the positive root at identity. Enumerate the four adjacent frames and exhaust the remaining eleven variables until one completion succeeds or there is none. Substitution fixes the anchor and embeds the old roots as outer-zero subroots with their original frames. Every contact stays legal. The nested patches contain cubes of unbounded radii, so their union is a tiling. After one step, slot 1 of the positive root is completely enclosed. Close these realized lists under all sixteen child maps. Each image occurs in the substitution of a whole tiling.

| Computation | B | F |
|---|---|---|
| P₀ upper sets until equality | 271,076 → 28,603 → 17,430 → 14,957 → 14,690 → 14,690 | 18,632 → 1,026 → 887 → 884 → 884 |
| All finite lists including incomplete | 11,634 | 719 |
| Orthant quadruples with a completion / tried | 7,744 / 7,744 | 560 / 600 |
| Cumulative lower sets | 7,744 → 11,125 → 12,268 → 13,723 → 14,410 → 14,681 → 14,690 | 560 → 668 → 758 → 832 → 844 |

For B the sets coincide, including all membership flags in H’s table (original workspace: `../pins/extensions/U/global.tsv`). For F the first upper set at stabilization has **40 excess rows**. My initial assumption that every member of this upper set should be live failed. Comparing with the independently checked tags removed precisely [these 40 dead rows](review-f129/runs/globalExact/F129.discard.tsv). The remaining set equals the constructive lower set. This is a legitimate use of liveness as a necessary condition for global realization, entirely downstream of the all-compatible Pr calculation.

### A second check on the 40

Fix a vertex v that is the common **point translation** of a chair and one of its zero-translation neighbours. Their centres are v plus sign vectors. By [the initial-rule parity calculation](period.md) the only possible owners of the adjacent cell in sign orthant s have centre v or v+s. A chair centred at v would have to omit at least the two distinct cells already owned, impossible. Thus there must be a chair at each v+s. To determine its missing direction, walk the sign cube from the known chair. Adjacent incident cells are owned by distinct chairs with centres differing by ±2eᵢ. From G, if the first direction is its sign vector, the next has direction s or −s. The latter omits its incident cell. Induction gives direction s at every site. All sixteen chairs have common anchor v.

Consequently, the four marked zero neighbours must extend to a compatible assignment of the other eleven orthants. The [independent corner test](review-f129/scripts/stars.cpp) removes 40 of F’s 884 and none of B’s 14,690, before using any shell data. This argument concerns a **global tiling already known to use P₀**. It is unrelated to reducing the C1 computation to a subset of zero poses. An arbitrary first enclosure need not complete the orthants.

## Symmetries

The [marked hierarchy](logic.md) first bounds the group by 192. H’s stronger argument (original workspace: `../pins/extensions/U/SYMMETRY.md`) applies to every such tiling with literal full frames. A finite isometry group fixes the average of an orbit. If m coordinates of that point are integers, 2ᵐ closed lattice cells meet it. A symmetry fixing one such cell must preserve its unique owner. Fixing that marked frame and anchor forces the identity. The action on those cells is free, so the order divides **16**. This allows nonidentity rotations.

For B the bound is attained. The signed rows A=(−4,1,2,3) and B′=(1,−2,3,−4) generate sixteen frames, one per sign pattern. Their four directed adjacency frames at anchor zero occur at explicit depth-two address pairs in the reproduced log (original workspace: `../runs/collarsH/symmetry.log`). The orthant exhaustion is invariant under this group. A triple consisting of the identity, A and its inverse at that anchor occurs globally but never in a single finite patch, as H’s backward table and forward closure (original workspace: `../runs/collarsH/global.log`) both check. Conversely the alternating exhaustion is asymmetric. For any image of a tile, both lie in one sufficiently large ancestor. Uniqueness makes that marked ancestor invariant and its stabilizer is trivial. I do not transfer attainment of 16 to a different table without a witness.

## Reproduce and decode

~~~sh
python3.12 -B scripts/replay.py collarsH extensions checkHGlobal
python3.12 -B scripts/replay.py globe extensions repeatGlobal
python3.12 -B scripts/replay.py stars extensions repeatCorners
~~~

[Independent log](review-f129/runs/globalExact/run.log) · B masks and paths (original workspace: `../runs/globalExact/B563.globe.gz`) · B frames (original workspace: `../runs/globalExact/B563.stars.gz`) · [F masks and paths](review-f129/runs/globalExact/F129.globe.gz) · [F frames](review-f129/runs/globalExact/F129.stars.gz) · [F local IDs](review-f129/runs/globalExact/F129.ids.tsv). In each globe file the fields are the hexadecimal P₀ bit mask, a finite flag and, when available, the zero-based orthant row and child-slot path in hexadecimal. Bit j refers to pose j after the two header lines of B’s (original workspace: `../runs/globalExact/B563.poses.gz`) or [F’s](review-f129/runs/globalExact/F129.poses.gz) pose list. The first path digit is outer zero. A stars row gives sixteen indices in the lexicographic list of 192 proper signed row tuples. The first output sign is the low bit of its orthant index. The raw F file retains the 40 excess rows without a witness, so use the [discard list](review-f129/runs/globalExact/F129.discard.tsv) or [post-filter status](review-f129/runs/globalExact/status.json). The upper bound before exclusion is deliberately preserved.

## All 22 representatives in the narrow slice

[Exact rows](review-f129/runs/stars/stars.tsv) · [Reproduction log](review-f129/runs/stars/run.log) · [Upper and lower algorithm](review-f129/scripts/globe.cpp) · [Orthant test](review-f129/scripts/stars.cpp) · [Enclosure and presence prerequisite](slice.md)

The same forward recursion and orthant search ran on every one of the 22 passing representatives. Each has an identity outer-zero frame and the separately verified parent and presence properties. For each one, the descending upper set equals the constructed lower set. All 7,744 anchor quadruples tried per representative have completions. The attained counts range from **14,654** for R011 to **16,839** for R026. The counts complete within single finite patches range from **8,076** for R010 to **13,070** for R026. The files for R009 match B’s pose list, frame assignments and masks byte for byte. These are per-table counts. The result transfers by conjugation to the 528 labelled tables, without implying that a particular marked table is counted 528 times. Only B among these 22 has the full dead/live census here. The additional evidence for F is for a different table.
