# Complete compact-seed certificate on the 12-by-4 alternating domain

26 December 2026. **Result:** all 48 predeclared tables have a complete finite odd-offset C1 obstruction via the [twelve-state criterion](twelve-state-prerequisite.md). All compact seeds occur in the actual level-two/three substitution patches. There are 33 newly excluded table identities after exact deduplication. This is not a full positive C1 closure/equality check or a global nonexistence theorem. No broader closure scan or parameter expansion was performed.

## 1. Exact scope and activation

Use the [same domain](alternating-recipe-dependencies.md) as the preceding local dependency audit: adjacent cyclic representative $p=\pi_{0011}$ ranges over its twelve even permutations; alternating representative $A=\pi_{0101}$ ranges over the four even permutations commuting with $\sigma^2$. Fix the translated central and outer-zero frames to identity, retained singleton $e_3=(0,1,3,2)$ and its half-turn-induced $e_1$, independently free singleton slots at (5,1), and triple representative $(0,1,3,2)$. The other frames are induced by the previously defined cyclic equations. Each labelled frame table is off-half-turn. These are the same 48 declared parameter points, not a new family: the [manifest](../evidence/alternating-compact-cover/manifest.json) pins the earlier dependency-audit manifest and the p/A domains.

For each table $F$, compute $R_F(s)$ and $R_F^2(s)=\bigcup_{r\in R_F(s)}R_F(r)$ with terminal state $s=(0,1)$. Recall $U_F(a,b)$ is the exact set of zero-translation requirements of the genuine double-sign parent at shift $4e_a$:

$$U_F(a,b)=\{(\pi_v^{-1}E_b\pi_{v\oplus e_a},0):v_b=0\},$$

and $K_F(s)=\bigcup_{u\in R_F^2(s)}U_F(u)$. Here $E_b$ is the single-axis sign flip, $v\in\{0,1\}^4\setminus\{1111\}$; each relative frame is proper. The oriented obligation keys $(u,v)$ use one orientation per flip pair ($v_a=v_b=0$), and we include inverses. All definitions, panel-boundary conventions and registered-model assumptions are as in the [exact geometry proof](twelve-state-prerequisite.md#1-hypotheses-and-geometry). For every such table:

$$K_F(s)\subseteq P_0(F)\Longrightarrow\text{necessary C1 is false}.$$

The proof forces the $4\to2\to1$ double-sign parent implications and a final noninteger halved translation. It does not require that local parent configurations extend to a global tiling.

**Activation is recomputed**, not inherited from the baseline A slot 0. The exact distribution of $|R_F^2(s)|$ across the 48 cases is:

| States | Tables |
|---:|---:|
| 4 | 2 |
| 5 | 7 |
| 6 | 9 |
| 7 | 16 |
| 8 | 10 |
| 9 | 4 |

Relative to A=0 at the same p value, 29 tables have changed state sets, accumulating 33 additional state instances and zero lost state instances (a finite result for this domain). There are 65 extra contact instances in 22 tables from the newly active states, even after recomputing all baseline-state requirements using the changed frame table. This is why merely lifting the three previously difficult contacts would not suffice.

## 2. Exact witness cover

For every p, active ordered obligation $(u,v)$ and A slot, compute the actual required zero-translation frame $\pi_v^{-1}E_b\pi_{v\oplus e_a}$. A fixed address pair $\alpha,\beta$ at depth 2 or 3 is valid precisely when its evaluated anchors agree, its relative frame equals the required frame, and the relative shape shares a genuine unit panel. Use the [finite-address formulas](address-variation-witnesses.md). The address finder bins equal integer anchors and tests the exact one-negative-row condition, which is equivalent to panel contact for zero-translation chair poses. It enumerates the finite level-two/three patches of these 48 tables only.

For each fixed p-slot, group obligations by $(u,v)$ and form exact guards over the four alternating values. The guard is the subset of **active** slots where the same address pair gives the required contact. Select a cover and store assigned slots disjointly. The proof records all active and inactive evaluations, absolute poses, target pose, depth and guard for every selected pair.

| Witness class | Records | Assigned active obligation instances |
|---|---:|---:|
| Uniform support-free (addresses avoid 6 and 11; target constant) | 300 | 975 |
| Support-free with target-frame guard | 133 | 133 |
| Variable-frame guard | 55 | 192 |
| **Total** | **488** | **1,300** |

There are 400 distinct per-p oriented obligation keys. The 1,300 active instances are occurrences of such keys/slots, not distinct contact poses. Deduplicating targets and their inverses within each table gives 1,296 required contact instances in total. All 1,300 obligations are covered; there are zero missing $L_3$ contacts.

- Uniform support-free addresses omit the only two varying alternating children, 6 and 11. If the corresponding target is also constant over all four values, the previously proved footprint argument gives the identity independently of the alternating representative. For example p-slot 0, state (0,1), outer v=0000: addresses (1,8)/(5,12), anchor (0,4,4,4), relative frame (2,-4,1,3) (signed one-based notation), for all four values.
- In a support-free target guard, the witness itself is independent but the requested rotation changes with the parameter. For example p-slot 0, state (1,3), outer v=1010: (4,10)/(12,10) has fixed zero-anchor relative frame (-4,2,3,1) and only matches the required frame at A-slot 1, which is the active slot for this obligation. The exact active-domain guard, not an unconditional target identity, is the proof.
- Variable-frame guards include 41 records valid at all four A values (164 assigned instances), plus 14 conditional records. Some uniform guards have simple algebraic proofs: p-slot 0, state (0,1), outer v=0010, left (1,2,13), right (2,3,11) share anchor (4,4,0,8). The left rotation $H_L$ is fixed; on the right only the final frame $h_{11}=D_w\pi_w(A)$ varies. With fixed prefixes,
  $$H_L^{-1}h_2 h_3 D_w=(1,3,-2,4)=\pi_v^{-1}E_1.$$
  Hence $H_L^{-1}H_R(A)=\pi_v^{-1}E_1\pi_w(A)$ identically for all alternating values, with no change of the final anchor term. The remaining guarded records have exact exhaustive four-value predicates, not uniform algebraic claims beyond this domain.

The certificate contains the complete contact sets. In 44 tables all requirements occur already in $L_2$. In four, exactly one additional distinct contact is absent at level two and occurs in level three:

| (p slot, A slot) | L3-only contact (relative frame, translation zero) |
|---|---|
| (1,0) | (1,3,2,-4) |
| (1,3) | (2,1,-3,4) |
| (5,0) | (1,3,2,-4) |
| (5,1) | (1,3,2,-4) |

The explicit witnesses ensure $K_F(s)\subseteq L_3(F)$ for every table. As $L_3(F)\subseteq P_0(F)$, the fixed 4→2→1 chain is a **complete negative C1 certificate** for each table. This is more than observing some local contacts: every actual active requirement is covered and the chain replays. It is not a positive full-C1 equality proof, a C2/C3 certificate, or a physical monotile construction.

## 3. Independent checks, broken newly active control, exact deduplication

The verifier imports no cover generator or search finder. It reconstructs the 48 sets of frames independently, computes $R,U$ from actual parent contact sets using the independent direct geometry routines, materializes actual level-two and level-three patches, and finds contacts from unit-cell ownership/adjacency. It checks all source/target identities, every active/inactive guard and selected address pair, the uniform support-free condition, exact newly active states and both L2/L3 required-contact sets. Starting with $K_F(s)$ alone, it directly replays the compact 4→2→1 proof on every table. Counts and prior-exclusion IDs independently match.

**Broken new-state control:** at p-slot 0, A-slot 2, state (2,0) is newly active compared with A=0; its required seed (-2,1,3,4) at zero translation (and the inverse (2,-1,3,4)) is absent even from the requirements of the old-state set recomputed on the changed table. It is present in the actual patch. For oriented $v=0100$ the inverse contact is witnessed by (1,3)/(3,5), equal anchor (0,0,4,0), independent of the alternating orbit. Removing this seed and inverse from the complete compact seed set makes the direct chain fail at an aligned missing prerequisite. This checks that the audit does not silently omit newly active requirements. Restoring the seed makes the proof work; a missing prerequisite is not C1 survival.

**Deduplication:** all 48 are distinct off-half-turn table IDs; hence none can overlap the disjoint exhaustive cyclic/strict half-turn families. Compare against the prior two pilots, the source/reflected guarded fiber (their full IDs are in the twelve-state artifact), and the address variation's 12 proved cases. The earlier local dependency audit had no C1 exclusions. The exact overlap is 15: all 12 A=0 cases, plus p-slot 2 at A-slots 1,2,3. The other 33 IDs are listed explicitly in the summary and independently matched. No symmetry quotient or overlapping prior IDs are counted twice.

| | Tables |
|---|---:|
| Complete negative certificates in this audit | 48 |
| Already excluded | 15 |
| **New exclusions** | **33** |
| Inconclusive in this domain | 0 |
| Positive C1 passes | 0 |

Cumulative distinct conditional C1 exclusions in the 1,990,656-table labelled family: **167,879**. **1,822,777 remain unclassified.** The new counts come from complete sufficient seed proofs, not the previous local-contact observations.

## 4. Reproduce and next decision

Python 3.10+, standard library, from repository root:

```bash
python3 experiments/alternating_compact_cover.py
python3 experiments/verify_alternating_compact_cover.py
```

- [Manifest](../evidence/alternating-compact-cover/manifest.json), [48 cases and activation/seed lists](../evidence/alternating-compact-cover/cases.json), [488 complete guarded witnesses](../evidence/alternating-compact-cover/guard-cover.json).
- [Exact counts and 33 new IDs](../evidence/alternating-compact-cover/summary.json), [new-state control](../evidence/alternating-compact-cover/new-state-control.json).
- [Independent direct patches and replay results](../evidence/alternating-compact-cover/direct-patch-results.json), [independent counts/control](../evidence/alternating-compact-cover/independent-check.json), [logs](../evidence/alternating-compact-cover/verify.log), [digests](../evidence/alternating-compact-cover/digests.json).

**Most promising next step:** the finite alternating-variable extension is now complete; the next structural bottleneck is the changing target frames and the remaining alternating-frame-dependent witnesses. Reuse the word-normalization approach on the 55 variable-frame records (especially the 41 already valid at all four A values), looking for final-factor identities or simple guard equations; then account for the 133 support-free but target-guarded records. The aim is a compact symbolic proof that can be extended to a further variable, instead of multiplying table scans. An immediate mechanical opportunity is the already proved coordinate reflection transport of this 48-table domain, with exact deduplication; it would add exclusions without an additional closure search but would not explain new seed identities. Neither a reflected extension nor a third-variable study was run here.
