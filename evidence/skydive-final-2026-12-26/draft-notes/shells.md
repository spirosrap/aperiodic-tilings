> **Draft companion:** [Public evidence map and exact archive members](README.md). Original workspace-only references are retained as text.

# Shared shells and child presence

Working index (original workspace: `../README.md`) · H’s sealed audit (original workspace: `../pins/releaseH/H/AUDIT.md`) · archive (original workspace: `../pins/releaseH/H/chair-audit.zip`) · artifact formats (original workspace: `../pins/releaseH/H/REPRODUCE.md`) · H, K, N pin (original workspace: `../pins/releaseH/manifest.json`)

**Current finding.** For B’s exact marked table (original workspace: `../pins/initial/B/candidate.json`) H’s complete live/dead vector and **both** of K’s vectors agree in every position. My enclosure search, using the independently rebuilt P*, matched every H enclosure, parent bitset, compatible central-enclosure index and child-presence test. All three streams of positive shell witnesses passed an additional cell-by-cell check. The independent shared-shell search (original workspace: `../runs/compareSupport/run.log`) also matched the entire liveness vector. The finite C3 proof below can also be checked without needing the precise number of live rows.

## What is counted

Fix one fully framed chair T in the identity pose. An enclosure E consists of its panel neighbours, pairwise legal and covering all 64 panels. The notch accounts for the difference between 64 panels and 61 distinct adjacent exterior unit cells. A row is live only if **one common extension** covers all remaining panels of T and every member of E, with no overlaps and every pair of touching tiles allowed. A possible completion at each neighbour separately does not suffice. The liveness bit says nothing about infinite extendibility.

| Compatible parents | Compatible E′ for the centre | Live rows | Dead rows | Example row |
|---|---|---:|---:|---|
| none | no parent to test | 0 | 615,638 | 16202 |
| one | none | 0 | 129,608 | 16201 |
| one | one | 86,408 | 156,608 | 2914 live, 0 dead |
| **All** | | **86,408** | **901,854** | **988,262 first rows** |

**Presence is a separate quantifier.** There are 372,624 one-parent rows and no multiple-parent rows. The 243,016 compatible (E,E′) pairs include 156,608 dead E. All 3,888,256 exact child positions were present in the union. Of those, 2,494,954 were missing from the first patch and restored by E′. The obligatory live subset uses 1,382,528 child positions. Rows 0 and 2914 both use role 8 and E′ index 532591. Only the latter admits a shared shell. Joined row examples, counts and digests (original workspace: `../runs/geometry/B563.json`) · decoded poses for 2914 and 16202 (original workspace: `../runs/zipH/rows.json`) · H’s worked cases (original workspace: `../pins/releaseH/H/results/worked-examples.json`).

## Why this tests U and Pr

* For each of the 16 child slots, the equality between T and that child fixes the entire parent pose. Test all 16 sibling poses against T and E. Exact duplicates agree. A different marking in the same cells conflicts. This produces the parent mask without assuming a hierarchy.
* In an outer slot the central sibling shares a panel with T. Compatibility forces its actual occurrence in E because the adjoining cell already has a unique occupant. For the central slot the centre is T. All siblings must already be present in that case. Another compatible enclosure of T would have the same occupants.
* For zero-parent rows my checker (original workspace: `../scripts/covers.cpp`) takes the **actual** neighbour covering the notch cell, without assuming a parent. A shared shell would enclose that neighbour too. Any compatible enclosure there must include the reverse pose of T by the same occupied-cell argument. All such enclosures are exhausted by transporting the enumerated first covers and excluding conflicts with T and E. None works in the zero-parent class. Thus these rows are dead. Conversely a compatible E′ alone cannot prove liveness.
* For an outer unique parent, the selected actual neighbour is its centre, checked by exact slot and pose. Every compatible E′ must supply every missing child. My [first-cover run](review-f129/runs/covers/run.log) tests this without reading shell tags. My second test (original workspace: `../scripts/kall.py`) used K’s search from all poses without the forced inverse or any liveness filter. It enumerated the full list for **every compatible parent**, matching all E′ identities and all child tests in this log (original workspace: `../runs/kall/run.log`). K’s original replay loop (original workspace: `../pins/releaseH/K/replay.py`) at this capture only calls its Pr routine for live E. That loop alone does not establish the larger pair count.

## Reconciliation and controls

The join (original workspace: `../scripts/join.py`) sorts by full signed rows, integer translation, then the sorted tuple of neighbour IDs, all zero-based. It checks equal pose dictionaries and exact row keys. H’s 4,623 second poses and K’s 3,388 filtered poses map inside K’s 10,355 raw poses. All three selected identical shells on 5,114 live rows, two different shells on 47,158, and three on 34,136. Existence allows alternatives. The independent validator (original workspace: `../scripts/geometry.cpp`) transformed odd cell centres, checked disjointness, all directed panel contacts including new–new, all required coverage and all siblings on **259,224** saved witnesses. It rejected overlap, deletion and an equal-shape proper frame 3-cycle. Validation log (original workspace: `../runs/geometry/run.log`) · K’s raw search (original workspace: `../pins/releaseH/K/results/wide.log`) · H’s solver and negative reconstruction (original workspace: `../pins/releaseH/H/check_shells.py`).

The H archive SHA-256 is `949c5828e6b5144aba129b578ff886b21113a5eae13697eff8114f0af47e39a6`. ZIP and control replay (original workspace: `../runs/zipH/run.log`) checked both ZIPs and the internal manifest. All sealed H source and scientific results match the preceding census capture. Only the reproduction text and replay log changed among listed files. Binary liveness, one ASCII 1 or 0 per row with no newline, has SHA-256 `71841bc6b1f0205288556ce272ad7f7dd1b8b610a7c0ef705d9b266489736849`. The independent projection onto H’s 11-byte record format hashes to `15a43733c5c292906568a7388051cda3322fa8aea307ddedcfc02edcadb3ab35`. The last field records restored noncontacts only for existing E′. H manifest (original workspace: `../pins/releaseH/H/SHA256SUMS`) · K inputs (original workspace: `../pins/releaseH/K/INPUTS.sha256`).

## Distinct 129-pose table

Original candidate (original workspace: `../pins/initial/F/proof/results/candidate129.json`) · N’s corrected child export (original workspace: `../pins/releaseH/M/results/candidate.children.tsv`) · [reindexed results](review-f129/runs/geometry/F129.json). I checked the corrected translations and frames directly against the input, remapped N’s pose IDs, matched all 37,864 first rows and all 9,016 compatible central pairs and checked all 2,810 saved live witnesses. All first rows have one parent. There are 28,848 without E′. Of the 9,016 with E′, 6,206 are tagged dead. All 144,256 child tests passed with 92,554 restorations. The independent search reproduced all 35,054 negative classifications. The C3 evidence here comes from the enclosure and presence computations themselves, independently of the C1/C2 decision.

## Repeating these checks

From the integration directory with the bundled earlier atlas, covers and join outputs. Each final argument is a new directory name.

```sh
python3.12 -B scripts/replay.py zipH releaseH readerZipH
python3.12 -B scripts/replay.py covers initial readerPresence
python3.12 -B scripts/replay.py kall releaseH readerKAll
python3.12 -B scripts/replay.py geometry releaseH readerShells
```

The full H regeneration (original workspace: `../runs/auditH/run.log`) and independent fresh shell search (original workspace: `../runs/shared/run.log`) have separate logs. Those slower diagnostics are independent of the completed checks below. No finite patch check establishes an unmarked shape, physical facet program, off-grid exclusion or a physical monotile.

## K’s second, unfiltered file · 08:31 UTC capture

K subsequently delivered an unfiltered generator (original workspace: `../pins/checkC/K/no_filter.py`) with a pose dictionary (original workspace: `../pins/checkC/K/unfiltered/candidate.dictionary.json`) and all rows (original workspace: `../pins/checkC/K/unfiltered/candidate.ndjson.gz`). It starts each central search with the full language and the conflicts with the first patch, independently of all shell tags. Its traversal order differs. My new join (original workspace: `../scripts/unfiltered.py`) mapped each first tuple back to the H ordering and tested every parent pose, central neighbour tuple and final child mask. Every row occurred exactly once. **988,262 E, 372,624 (E,S), 243,016 (E,S,E′)**, with no differences. Comparison log (original workspace: `../runs/unfiltered/run.log`) · source hashes (original workspace: `../runs/unfiltered/sources.sha256`). Repeat with `python3.12 -B scripts/replay.py unfiltered checkC readerIndependentK`. This validates the supplied row stream and complements the earlier independent calculation. A separate package replay and forged-dead control remain distinct work.

## Independent shared-shell regeneration · 08:39 UTC

[Search log](review-f129/runs/support/run.log) · B row comparison (original workspace: `../runs/compareSupport/B563.json`) · [F row comparison](review-f129/runs/compareSupport/F129.json) · all witness checks (original workspace: `../runs/compareSupport/run.log`). Every liveness bit now agrees, including all 901,854 and 35,054 negative rows. Our positive solutions often differ. For the 129 table only one entire second shell coincided with N’s choice. Both complete streams passed direct geometry tests.

For each first neighbour A that occurs in some first enclosure, generate A times each relative pose in P*. A necessary new shell tile touches such a neighbour. A tile touching or overlapping T cannot be new because T is enclosed already. This leaves 10,355 second poses for B and 2,563 for F. For each row, delete conflicts with the first patch and require an occupant for every uncovered boundary cell. All contacts, including between new tiles, use the entire P*. No parent inference, liveness label or Pr record enters the branch decisions.

The search (original workspace: `../scripts/shared.cpp`) with two exact domain reductions (original workspace: `../scripts/support.inc`) excludes a redundant cell constraint when another retained cell has a subset of its possible occupants. For each required cell x it removes a candidate tile if that tile neither covers x itself nor can coexist with any remaining coverer of x. A valid simultaneous shell survives both operations. Deferring some tests for large domains cannot remove a solution. Branching takes an uncovered cell and tries each remaining occupant until there is a witness or none can succeed. The positive witnesses were compared and checked outside the search. The logs show that all negative rows here already had empty domains initially or after the necessary support test. The slower original run without these reductions is a separate diagnostic.

```sh
python3.12 -B scripts/replay.py support releaseH repeatDirect
python3.12 -B scripts/replay.py compareSupport releaseH repeatComparison
```

## Rebuilt records and a second way to verify every dead case

**26 December, 08:52 UTC.** The complete H regeneration (original workspace: `../runs/auditH/run.log`) finished with status zero. Rebuilt hashes (original workspace: `../runs/auditH/regenerated.sha256`) match the release on the entire parent/presence stream, the live witnesses, the edge table, P₀, both coarsening stages and final Σ. Fault tests (original workspace: `../runs/auditH/faults.json`) include wrong signs, parity, origin, row convention and slot errors. The sealed audit (original workspace: `../pins/releaseH/H/AUDIT.md`) can now be used alongside the independent computation. The original deliberately slow unpruned diagnostic is still separate.

For each negative row the new elimination program (original workspace: `../scripts/dead.cpp`) constructs the unpruned second-pose set from odd doubled cell centres. It ignores all parent, liveness and pruning metadata. It records a list of required exterior sites. At a listed site x take every currently possible occupant. A true shell must use one of them. Retain only tiles equal to, or compatible with, at least one of those occupants. An empty occupant set ends the contradiction. The order of sites is a proof choice. We make no converse claim for a nonempty domain.

| Input | Immediately empty | Further deductions | Longest trace in this proof | Remaining, all with checked witnesses |
|---|---:|---:|---:|---:|
| B | 826,156 | 75,698 | 99 sites | 86,408 |
| F | 30,743 | 4,311 | 47 sites | 2,810 |

Construction log (original workspace: `../runs/dead/run.log`) · B site codes (original workspace: `../runs/dead/B563.points`) and proofs (original workspace: `../runs/dead/B563.elim.gz`) · F site codes (original workspace: `../runs/dead/F129.points`) and proofs (original workspace: `../runs/dead/F129.elim.gz`) · Independent stream reader (original workspace: `../scripts/readproof.cpp`) and replay (original workspace: `../runs/readproof/run.log`). The reader regenerates the first covers and candidate geometry from P*, then checks the compressed refutations and actual witness IDs without searching. Both liveness vectors matched these digests (original workspace: `../runs/readproof/flags.sha256`). An invalid site, an unfinished contradiction, a duplicate tile and a truncated positive shell were rejected on each table. It shares first-cover enumeration and the pose universe builder with the direct search. The refutation generator uses a different coordinate implementation. No dependence on H’s dead labels enters either program.

Each row in a decompressed proof has a little-endian unsigned 16-bit length k and k unsigned 16-bit indices into the corresponding site file. An empty list requires a record in the positive stream. In that stream each line gives the sorted first-cover index, length and second-pose IDs. The dictionaries use signed row lexicographic order then point translation. B witnesses (original workspace: `../runs/support/B563.witness.gz`) · B dictionary (original workspace: `../runs/support/B563.outer.gz`) · F witnesses (original workspace: `../runs/support/F129.witness.gz`) · F dictionary (original workspace: `../runs/support/F129.outer.gz`). Lengths and positive shells can differ legitimately between solvers.

### Pr negative control

K’s Pr-only clean run (original workspace: `../runs/kPrClean/run.log`) regenerated all compatible pairs from the candidate alone and compared the entire uncompressed stream. Its synthetic control (original workspace: `../runs/kPrClean/candidate.forged.json`) adds eight directed contacts to the input language. The live first patch now admits two central enclosures. One joint patch has an actual shared shell and all 16 children. The second has an equal-support replacement of child 0011, a membership mask of 0xffef instead of 0xffff and a contradiction after 15 site deductions. In particular restricting the **second** enclosure by joint liveness is unsound for the stated Pr quantifier. The replacement is a frame transposition, and the enlarged language is artificial. This example makes no assertion of coarsening closure.

The later Pr-only ZIP (original workspace: `../pins/sealed/K/chair-C3-Pr-only.zip`) changed the two Markdown files and internal checksum list only. The prior replayed copy (original workspace: `../pins/reset/K/chair-C3-Pr-only.zip`) and its scientific files are preserved. K’s full archive (original workspace: `../pins/sealed/K/chair-C3-full.zip`) is a distinct replay. Source and object digests (original workspace: `../pins/sealed/K/ARCHIVES.sha256`).

### Independent check of B’s 1032 control

Specific table (original workspace: `../pins/control/B/control-1032-v1/1032.json`) · ZIP (original workspace: `../pins/control/B/control-1032-v1.zip`) · archive replay (original workspace: `../runs/control1032/run.log`) · new cell proof (original workspace: `../scripts/control.py`) · independent log (original workspace: `../runs/remarkChecked/run.log`) · exact changed contacts and collisions (original workspace: `../runs/remarkChecked/checked1032.json`) · S cross-check (original workspace: `../pins/report/T/results/1032.log`). ZIP SHA-256 is `e1d3e33d0982ad8b641c12ad07d3873a37bd0f3b96b1b18d7e77ed6ae290b994`.

The label 1032 identifies this particular table by its outer-zero word. The derived P₀ has size 112, rising to 488 and 745 with exact reproduction and 3,692 oriented triples. I generated all 4,096 third-level chairs and extracted both full layers around address 010. Digits are hexadecimal child numbers with 0 central and 1 the outer zero. Re-mark 011 from identity to signed rows (2,1,4,3), with anchor (4,4,4,4) unchanged. This proper change preserves every occupied cell. Seven of its ten affected contacts belong to P₀ and the other three enter at the next coarsening round. All 218 touching pairs pass, including all 104 among the 66 additions. The required 17 × 64 = 1,088 panel incidences of the enclosed tiles are covered. The wider 83-tile patch has 1,504 unordered shared unit faces. These counts measure different objects.

Every role of T determines a forced parent. In all 16 cases a marked child collides with an already occupied cell in the **first patch**, before imposing the added tiles. Reverting 011 restores exactly role 0. This legal live patch violates U, so C3 fails for this table. Infinite extension of this particular patch is unnecessary for that refutation and is not established. No conclusion about another table or physical realizability follows.

```sh
python3.12 -B scripts/replay.py auditH releaseH reproduceH
python3.12 -B scripts/replay.py kPr reset reproducePr
python3.12 -B scripts/replay.py dead releaseH newRefutations
python3.12 -B scripts/replay.py readproof releaseH checkedProofs
python3.12 -B scripts/replay.py remark control newControl
```

### N’s finalized independent release for F

Sealed archive (original workspace: `../pins/reset/M/release/chair129-audit-v1.0-34bc2c22.tar.gz`) · N report (original workspace: `../pins/reset/M/REPORT.md`) · full rebuild (original workspace: `../runs/rebuildN/run.log`) · case 448 (original workspace: `../runs/rebuildN/candidate.separate_example.json`). The 23,950,964-byte TAR has SHA-256 `ffbfb5ff240db247dee979e59a262b8377b9c6b731def5b0ae5293053563a4ef`. It matches the final child translations and the exact 293-byte input. The clean C++ and Python replay matched all 94 data files and 25 evidence files bytewise. The 3D published case, the canonical 4D offset, frame mutations and corruptions behaved as specified. Preserve the read-only input mode during extraction. Python’s data filter sets owner-write on files, so our corrected recipe validates the path prefix and file types and preserves the recorded TAR permissions with the tar filter.

The recomputation found 3,276 first enclosures where every neighbouring chair can be enclosed separately, but **466** still have no common shell. Case 448 is a direct test. N initially admits second poses from all 129 contacts, giving 3,048. Our universe uses the 88 contacts actually present in some first cover and gives 2,563. The smaller universe remains exhaustive because every necessary added tile touches a present first neighbour. The different candidate counts disappear on the exact case-by-case liveness comparison. Repeat with `python3.12 -B scripts/replay.py auditN reset rebuilt129`.

## Final archive checks and the stronger question

K’s 59dbff3f archive (original workspace: `../pins/sealed/K/chair-C3-full.zip`) · Full reconstruction (original workspace: `../runs/fullK/run.log`) · Summary (original workspace: `../runs/fullK/SUMMARY.json`) · N’s compact archive (original workspace: `../pins/proofs/M/release/chair129-compact-v1.0-34bc2c22.tar.gz`) · Separate replay (original workspace: `../runs/compactN/run.log`)

K’s clean reconstruction matched all 120 compared evidence files. This includes both search variants, the all-compatible Pr enumeration and the extension to the 38 B representatives. The two socket counts should not be substituted for each other. When T is itself central, the neighbour in its socket is external. There are 61 compatible reverse enclosures at that neighbour for this one first patch and just one at the actual centre T. Hence 243,076 socket pairs versus **243,016 central pairs**. A later K supplement asks separately about a shell for the joint patch. This extra condition never restricts the Pr test used here.

The new compact N check verifies 605,824 family tests, 409,882 direct exclusion queries and all live and dead claims. It shares geometry with N’s short proof but bypasses a negative solver log. It is another check on the same 129-rule candidate. [Global occurrence](global.md) asks a stronger question than the availability of a shared shell.

~~~sh
python3.12 -B scripts/replay.py fullK sealed myAllK
python3.12 -B scripts/replay.py compactN proofs myNCompact
~~~

### Joint liveness measured independently of Pr

K’s updated full archive (original workspace: `../pins/joint/K/chair-C3-full.zip`) · Quantifiers and example (original workspace: `../pins/joint/K/JOINT.md`) · Pr-only archive (original workspace: `../pins/joint/K/chair-C3-Pr-only.zip`) · Replayed supplement (original workspace: `../runs/jointSupplement/run.log`) · Per-role statistics (original workspace: `../runs/jointSupplement/stats.json`) · Concrete dead example (original workspace: `../runs/jointSupplement/982198.json`)

I compared the members of the updated archives with the prior clean rebuild. The original evidence bytes agree. The differences are additions and report or summary machinery, as listed at the top of the replay log. I replayed the forged control, the joint searches, positive witnesses and empty-cell refutations from the extracted archives. The new full ZIP SHA-256 is `dc6c2d25ec1f13c399a09c12c5bed98fe836450fc036581aa2380a4f2d9ac01b`. The new Pr-only ZIP has digest `b58e8a3ee580d71082afd0020585669cd689cceee985c8d917d07eef83c49c1f`.

| Outer T and E | Joint patch dead | Joint patch live | All compatible pairs |
|---|---:|---:|---:|
| Dead | 156,608 | 0 | 156,608 |
| Live | 51,645 | 34,763 | 86,408 |
| All | 208,253 | 34,763 | 243,016 |

A joint extension would cover every exposed panel of the union of the first patch **and** the compatible enclosure at the centre. Restricting any such extension proves outer liveness. The converse fails. In row 982198 the marked pose of each sibling is present, and the first patch has a 41-tile extension. Completing the 21-tile union would have to occupy 617 exterior cells. The 2,781 possible occupants are tested for simultaneous support. An empty cell after sound deletion suffices for failure. A deleted pose would have to coexist with some occupant of every required cell, possibly itself. Checking incompatibility with every remaining occupant of one such cell justifies that deletion by induction. Applying a joint filter would omit **51,645** cases even within the live subset. All those cases were kept in the independent presence test.

~~~sh
python3.12 -B scripts/replay.py jointK joint freshJoint
~~~
