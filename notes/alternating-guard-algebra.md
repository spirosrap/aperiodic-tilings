# Algebra of the alternating-dependent compact seed witnesses

26 December 2026. **All 188 previously nonuniform-footprint records are now classified by exact algebraic predicates.** Of the 55 variable-frame records, 41 have literal final-child cancellation, eleven have a fixed-anchor conjugacy guard, and three have a moving-anchor conjugacy guard. All 133 support-free target guards solve a single matrix equation uniquely. The earlier complete 48-table negative C1 certificates are replayed, not enlarged. No new table, orbit parameter, address search or generic closure search is performed.

## Model and separated prerequisites

Use the precise [12-by-4 frame domain](alternating-compact-cover.md#1-exact-scope-and-activation), fixed terminal state $s_0=(0,1)$, adjacent representative $p=\pi_{0011}$ among twelve even permutations, and alternating representative $X=\pi_{0101}$ in the Klein four group
\[
\mathcal K=\{I,(01)(23),(02)(13),(03)(12)\}.
\]
Slots 0,1,2,3 have respectively the row permutations 0123,1032,2301,3210. Fix every other representative and both singleton slots as in the preceding compact cover, with identity outer-zero and central frames. Use proper signed-permutation rotations (192 possible), integer translations, labelled orientations, and interior-disjoint unit-panel contact; the negative-boundary convention is $[u,u+1]\mapsto[-u-1,-u]$. There is no assumption of full cyclic equivariance of the independently free singleton frames. We retain only the stated non-singleton orbit relations. Child translations are fixed: $\tau_0=\mathbf1$ (central), $\tau_v=4v$ for the 15 outer positions. Number children as central 0 then lexicographic outer vertices excluding 1111. Only children 6 (0101) and 11 (1010) have varying frame, with
\[
h_6=D_{0101}X,\quad h_{11}=D_{1010}SXS^{-1},
\]
where $S$ maps $e_i$ to $e_{i+1\pmod4}$, $D_v$ is the diagonal sign matrix. All other $h_i$ constant at each fixed $p$. The translation and bare-cell partition are independent of these marked frame choices.

For addresses $\alpha=(i_1,\ldots,i_m),\beta=(j_1,\ldots,j_m)$ at depth 2 or 3, let
\[
H_\alpha=\prod_{r=1}^m h_{i_r},\qquad T_\alpha=\sum_{r=1}^m2^{m-r}(h_{i_1}\cdots h_{i_{r-1}})\tau_{i_r}.
\]
The address digits in this audit are fixed integer sequences; only evaluation varies.
For an ordered state $s=(a,b)$ and outer $v$ with $v_a=v_b=0$, put $w=v\oplus e_a$, $G=E_aE_b$, where $E_a$ flips axis $a$. The required relative rotation is
\[
g(X)=h_v^{-1}G h_w=\pi_v^{-1}E_b\pi_w.
\]
The seed obligation is active iff $s\in R_F^2(s_0)$; equivalently there exist outer vertices $x,y$ such that $x_0=x_1=0$, $r=(\pi_x(0),\pi_x(1))$, $y_{r_0}=y_{r_1}=0$ and $s=(\pi_y(r_0),\pi_y(r_1))$. The stored activation paths list every such $(x,y)$ for each of the four slots. This predicate is separate from all address or target equations; it follows from the exact double-sign parent requirements in the [twelve-state proof](twelve-state-prerequisite.md). In particular, not every seed key is active in all four slots.

A fixed pair meets an active obligation iff the activation holds, $\Delta=T_\alpha-T_\beta=0$, $H_\alpha^{-1}H_\beta=g(X)$, and the pair shares a unit panel. The last condition follows here from actual nonoverlapping substitution patches and the target being a proper signed permutation with exactly one negative row at zero translation (the origin unit cells share a panel; two or more negative rows would give lower-dimensional contact). This geometric premise must be retained in any extension. A genuine contact need not meet the required frame; an inactive state need not require its target at all.

## 1. All 41 all-four records: literal final factor identities

Every one of the 41 is stronger than a mere four-value agreement. For 31 right-last records the sole occurrence of a variable child is the final right digit, exactly the target child $w$; the left address and right prefix use fixed children. Thus $H_\alpha=C$, $H_\beta=B h_w$, where $B,C$ are fixed matrices. Since final anchor terms involve only the prefix, both anchors are fixed and equal if the fixed translation equation holds. The relative identity is equivalent to
\[
C^{-1}B h_w=h_v^{-1}G h_w\iff C^{-1}B=h_v^{-1}G.
\]
For the ten left-last records the sole occurrence is the final left digit, exactly $v$, and $H_\alpha=B h_v$, $H_\beta=C$:
\[
h_v^{-1}B^{-1}C=h_v^{-1}G h_w\iff B^{-1}C=G h_w.
\]
These are group cancellation, not statistical patterns or a use of $X^2=I$. All 41 fixed coefficient equations and anchor equalities are recorded. They establish the relative identity for **any invertible substitution of that last frame** preserving fixed prefixes, fixed other target frame and translations, and the contact geometry if the new frame is a permissible proper chair pose. To establish a required seed in another model one must still establish activation and the partition/contact hypotheses separately. We assert neither beyond this domain. In the domain all 41 keys are active at all four slots.

Example (record 2,0; p-slot 0, state (0,1), v=0010): addresses (1,2,13)/(2,3,11). In signed one-based row notation $C=(-1,-2,4,-3)$, $B=(1,3,4,2)$, and $h_v=(1,3,-2,4)$. Left anchor terms $(0,0,0,0)+(0,0,0,8)+(4,4,0,0)$ and right terms $(0,0,0,16)+(0,0,0,-8)+(4,4,0,0)$ sum to $(4,4,0,8)$. The constant coefficient is
\[
C^{-1}B=(-1,-3,-2,4)=h_v^{-1}G.
\]
Hence cancellation holds before substituting X. At slot 0 the actual target is $(1,3,-2,4)$, and at slot 1 it is $(4,2,-3,1)$; both are witnessed by the same addresses and same anchor. On the left-last example (record 7,0; p-slot 0, state (0,2), v=0101) addresses (0,1,6)/(1,14,7), the left prefix $B=I$, $C=(2,-1,-3,-4)=G h_w$, both anchors $(4,8,4,8)$. Same cancellation works on the opposite side.

## 2. The remaining 14 variable records: cosets, not universal identities

Use words in constants and $X$; compose signed row matrices, merge constants, use $X^{-1}=X$ and $X^2=I$ (only now using the group restriction). The residual is $H_\alpha^{-1}H_\beta g(X)^{-1}$. The fourteen conditional records reduce exactly to
\[
C_0 X B X C_2=I\iff X B X^{-1}=D,\qquad D=C_0^{-1}C_2^{-1}.
\]
If a solution $X_0\in\mathcal K$ exists then the solution set is exactly the coset
\[
X_0 C_{\mathcal K}(B),\quad C_{\mathcal K}(B)=\{Z\in\mathcal K: ZB=BZ\}.
\]
Indeed $X=X_0Z$ gives $XBX^{-1}=X_0(ZBZ^{-1})X_0^{-1}$; cancel $X_0$. Each saved centralizer has order two, certified by its explicit commutations; the constant matrices, coset representative and centralizer are saved for every record. This provides an exact group proof of each two-slot frame predicate, not a heuristic.

Eleven of the 14 have fixed equal anchors and one variable final factor on the same side as the target, but the factor is **the other alternating child**. The distinct $SXS^{-1}$ versus $X$ prevents the literal same-child cancellation. In particular, record (63,0), p-slot 2 state (0,2), v=0101, has (2,11)/(10,4):
\[
S X S X=I\iff X S X^{-1}=S^{-1}
\]
where $S=(4,1,2,3)$ in signed one-based rows. Centralizer slots {0,2}; coset {1,3}. At slot 0 the equal anchor $(4,0,0,4)$ and adjacent unit cells exist, but actual rotation $(-3,4,2,1)$ differs from target $(2,1,-3,4)$. Slot 1 gives the correct target $(1,2,4,-3)$. This is a counterexample to the missing same-final-child assumption, even while the state remains active. The other ten fixed-anchor identities follow from their saved constant equations and the same group lemma.

For three records the variable frame appears before the last digit, so anchor equality needs its own proof. The four Walsh vectors $w_0=(1,1,1,1)$, $w_1=(1,1,-1,-1)$, $w_2=(1,-1,1,-1)$, $w_3=(1,-1,-1,1)$ are orthogonal, squared norm 4. Each $X\in\mathcal K$ satisfies $Xw_j=\chi_j(X)w_j$. Consequently
\[
X=\frac14\sum_{j=0}^3\chi_j(X)w_jw_j^t,\qquad \chi_j\chi_k=\chi_{j\mathbin{\mathrm{xor}}k}.
\]
Expand the exact anchor-difference word by applying these rank-one projectors from right to left, multiplying character indices by xor, and combining coefficients *before evaluating slots*. This rational algebra derives the following simple vector-valued identities; coefficients are stored, not interpolated from the four evaluations.

| Record | p slot; addresses | $\Delta(X)$ | Anchor and frame solution slots |
|---|---|---|---|
| (237,1) | 7; (11,11,10)/(15,4,11) | $(0,-4,-4,0)(1+\chi_2)$ | 1,3 |
| (305,0) | 9; (2,13)/(6,4) | $(2,-2,-2,2)(1+\chi_1)$ | 2,3 |
| (305,1) | 9; (2,13)/(6,13) | $(2,-2,-2,2)(1-\chi_1)$ | 0,1 |

For example (237,1) has exact expanded difference
\[
(4,-8,0,-4)+J X(0,8,0,8)+J X D_6 X(0,0,4,4),\quad
J=(-4,1,-2,3),\ D_6=(1,-2,3,-4).
\]
Substitution of the Walsh projector identity and collecting like characters gives the coefficient $(0,-4,-4,0)$ at both the trivial character and $\chi_2$, zero at the other two. $\chi_2$ is $+1$ at slots 0,2 and $-1$ at 1,3. Its frame predicate is separately $X D_6 X^{-1}=-D_6$, equivalent on this group to $\chi_2=-1$. The first broken anchor at slot 0 is left $(12,0,8,4)$ versus right $(12,8,16,4)$; no panel, incorrect frame. Slot 1 has equal anchor $(12,8,16,4)$ and correct rotation $(4,2,3,-1)$; actual adjacent cells $(12,7,15,4)/(12,8,15,4)$. Equality of the anchor and frame masks for all three is **proved by these exact predicates on the specified group**, not a general fact about variable-prefix addresses.

All fourteen records occur as seven complementary pairs, each covering four active slots via two disjoint two-point cosets. The complete guard-pair list is stored. Neither the individual failed guard nor the absence of an address of some prescribed grammar is a C1 pass.

## 3. The 133 support-free witnesses with variable target

Both addresses avoid children 6 and 11. Their anchor equality, frames and genuine zero-translation contact $q=H_\alpha^{-1}H_\beta$ are independent of $X$. However the required rotation has exactly one alternating target factor, hence admits $g(X)=C_0 X C_1$ with constants $C_0,C_1$ (if the alternating factor is inverted, this uses $X^{-1}=X$). Solving $q=g(X)$ yields
\[
X=C_0^{-1}q C_1^{-1}.
\]
This is unique in the group of matrices, then restricted to the declared four values. Every saved solution is in $\mathcal K$; no two alternating values can be served by the same constant witness for that *varying* target. The 133 records cover 52 keys: 25 with four active slots (100 records), six with two (12 records), 21 with one (21 records). The path predicate independently computes activation. The solutions cover every active slot exactly once; none treats activation as a geometric contact.

Example record (19,0), p-slot 0, state (1,3), v=1010, addresses (4,10)/(12,10), fixed $q=(-4,2,3,1)$, anchor $(4,0,8,4)$. $C_0=(4,1,2,3)$, $C_1=(3,2,-4,1)$; solving gives $X=(2,1,4,3)$ in signed rows, slot 1. At slot 0 the same physical panel still exists but this state is inactive and the target rotation would be $(1,3,2,-4)$. A second control (30,1), p-slot 1, slot 0 is *active*: a panel at $(0,0,7,3)/(0,0,7,4)$ gives $(2,4,-1,3)$, not $(1,3,-2,4)$. Thus anchor and contact alone do not discharge target-frame equality even when active.

## 4. Accounting and independent controls

| Algebraic class | Records | Assigned active instances |
|---|---:|---:|
| Right final cancellation | 31 | 124 |
| Left final cancellation | 10 | 40 |
| Conjugacy, fixed anchor | 11 | 22 |
| Conjugacy, moving anchor | 3 | 6 |
| Unique target guard | 133 | 133 |
| **Analyzed subtotal** | **188** | **325** |
| Previously uniform support-free | 300 | 975 |
| **Complete saved cover** | **488** | **1,300** |

The checker imports neither the symbolic producer nor the address finder; it reconstructs the same 48 frame tables and recursively materializes each patch with unit-cell ownership and direct face adjacency, using existing independent geometry code from the earlier verification. It independently computes actual parent contact sets, state activation, the required target pose, all guards and complete coverage. It checks 752 analyzed record/slot comparisons (including inactive slots), all 488 saved records for coverage, both literal coefficients, coset centralizer equations, anchor character polynomials, unique target solutions and every compact negative C1 replay. It shares the same registered chair model, child indexing, parameter conventions, saved witness input and previously reviewed compact implication; not a second formal proof assistant kernel. The symbolic normalizer's valid rules and group/projector derivations are given above, while the set of records fitting the patterns and coverage counts are exhaustive finite classifications on this domain.

A deliberately broken final digit control changes (2,3,11) to (2,3,6) in record (2,0) at slot 0, leaving the target unchanged. Left anchor stays $(4,4,0,8)$, right becomes $(0,0,4,12)$ and no panel exists. This breaks the literal final-child premise and then anchor equality, not the existence of the target elsewhere. Positive and broken-parameter controls for every conditional class are saved with actual unit cells. All independent patch comparisons passed.

All 48 table IDs are the same as in the previous compact cover (15 excluded before that cover, 33 newly excluded by that cover). **Zero new exclusions** here, zero inconclusive cases among these 48, zero positive C1 passes. Cumulative 167,879 conditional C1 exclusions and 1,822,777 unclassified of the labelled 1,990,656 family. The contact identities alone are not a C1 certificate; the complete K set and the independently replayed 4→2→1 implication are the negative certificate. Full positive C1 would require exact contact-language equality (not these restricted necessary tests); C2/C3 obligations, global tiling existence, recognizability and aperiodicity, and physical realization are separate. The bare chair itself tiles periodically. The model-conditional finite obstruction is not global tile nonexistence.

## 5. Reproducible handoff

From repo root (Python standard library):
```bash
python3 experiments/alternating_guard_algebra.py
python3 experiments/verify_alternating_guard_algebra.py
```

- [Manifest with source digests](../evidence/alternating-guard-algebra/manifest.json), [all 188 algebraic records and activation paths](../evidence/alternating-guard-algebra/records.json), [complementary and unique guard groups](../evidence/alternating-guard-algebra/guard-groups.json), [summary](../evidence/alternating-guard-algebra/summary.json).
- [Independent direct-patch checks and controls](../evidence/alternating-guard-algebra/independent-check.json), [producer log](../evidence/alternating-guard-algebra/generate.log), [checker log](../evidence/alternating-guard-algebra/verify.log).

**Recommended next decision:** do a dependency-footprint audit of all 488 records against the currently fixed triple-orbit children, with the triple still fixed. Mark separately the fixed prefix/anchor coefficients, target factors and activation path dependencies, and identify which of the proved final-factor cancellations would remain identities if a triple frame appeared solely as a matching final factor. Then determine the precise unresolved obligations on a *proposed* single-triple-value change, before authorizing that bounded test. This should be more informative than another sample or immediate 12-fold expansion: the present final-factor and coset rules give a concrete method to anticipate which of the existing certificates can transfer and which premises would need new proofs. No triple-variable experiment or wider scan has been run.
