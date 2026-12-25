# Twelve-state double-sign prerequisite criterion

26 December 2026. **Result:** an exact sufficient condition in terms of zero-translation contacts replaces the earlier 19-pose schedule with a local state dependency test. All 768 already certified source/reflected tables satisfy it, even for every terminal state. The selected terminal proofs use 9–13 aligned configurations instead of 19, and the new prerequisite is strictly weaker as an initial-seed predicate. No new tables or candidate searches.

## 1. Hypotheses and geometry

Use the exact [registered full-frame model](c1-rejection-implication.md): $U=\{0,1\}^4\setminus\{1111\}$; $C$ is the union of its closed unit cubes; proper signed-permutation rotations and integer translations; central child $(I,\mathbf1)$; outer children $a_v=(h_v,\tau_v)=(D_v\pi_v,4v)$ with parity-compatible permutation matrices $\pi_v$. The 16 children partition $2C$. Disjoint interiors and a shared unit codimension-one panel constitute a contact; lower-dimensional coincidences do not. Nothing in this derivation assumes cyclic or half-turn equivariance of the frame table $F$.

Let

$$\mathcal S=\{(a,b):a,b\in\{0,1,2,3\},\ a\ne b\}$$

be the twelve ordered states, $E_a$ the diagonal matrix flipping axis $a$ alone, $G_{ab}=E_a E_b$ (proper), and $p_m(a,b)=(G_{ab},m e_a)$ for $m\in\{1,2,4\}$. The order distinguishes the shift axis $a$ from the unshifted sign-flipped axis $b$. Let $D_F(p)$ be the complete ordered cross-child contact set for the two parent supertiles in poses $(I,0)$ and $p$, including inverses.

For the reference parent, lower unit-cell coordinates $x$ lie in $\{0,1,2,3\}^4\setminus\{2,3\}^4$. In the transformed parent, the two flipped lower coordinates are $x'_a=m-1-u_a$, $x'_b=-1-u_b$ for preimage cell $u$. The other coordinates equal $u_i$. This is the correct closed-interval lower-corner rule $[u,u+1]\mapsto[-u-1,-u]$ before translation.

The two parent interiors are disjoint because $x_b\ge0$ and $x'_b\le-1$. A unit face contact requires $x_b=u_b=0$, $x_a\in\{0,\ldots,m-1\}$ and $u_a=m-1-x_a$, with the two remaining coordinates equal. None of these cells is removed by the missing upper corner because the b-coordinate is zero. The counts are exactly $16m$ unit panels; the central child does not meet this b-face. The partition into outer children is independent of the unsigned frames.

- $m=1,2$: both b- and a-coordinate outer bits are zero on each side. Exactly the four same-index pairs $v,v$ with $v_a=v_b=0$ touch.
- $m=4$: all eight outer indices with $v_b=0$ touch, with the opposite index $w=v\oplus e_a$ (flip bit $a$), other bits unchanged.

These formulas exhaust panel contacts, not merely a selection of them.

## 2. The two local operators

Use the row permutation convention of the repository: the unsigned matrix $\pi_v$ has in row $i$ its unit entry in column $\pi_v(i)$, so $\pi_v^{-1}e_i=e_{\pi_v(i)}$. For state $s=(a,b)$ define

$$R_F(s)=\{(\pi_v(a),\pi_v(b)):v\in U,\ v_a=v_b=0\}\subseteq\mathcal S.$$

For $m=1,2$, relative pose from child $v$ to transformed child $v$ is

$$\left(h_v^{-1}G_{ab}h_v,\ h_v^{-1}(m e_a+(G_{ab}-I)\tau_v)\right)
    =p_m(\pi_v(a),\pi_v(b)).$$

Here $\tau_v$ has zeros in both flipped coordinates, and $D_v$ is positive on those coordinates. Each resulting pose is its own inverse. Thus the **exact** requirements are

$$D_F(p_m(s))=\{p_m(r):r\in R_F(s)\},\qquad m=1,2.$$

For $m=4$, write $w=v\oplus e_a$ for the eight actual pairs. Their relative translation is zero: $4e_a+G_{ab}(4w)-4v=0$. Since $D_w=D_vE_a$, the relative rotation simplifies:

$$h_v^{-1}G_{ab}h_w=\pi_v^{-1}D_vG_{ab}D_w\pi_w=\pi_v^{-1}E_b\pi_w.$$

The single flip $E_b$ is improper, but the complete relative rotation is proper because the parities of $v,w$ differ. The reverse pair appears on exchanging $v,w$. Hence define the exact inverse-closed zero-translation seed set

$$U_F(s)=\{(\pi_v^{-1}E_b\pi_{v\oplus e_a},0):v\in U,\ v_b=0\}=D_F(p_4(s)).$$

All repeated contacts are deduplicated as sets. The geometric proof above shows that these two formulas require no case-based matching heuristic or assumption about global extension of patches.

## 3. Compact sufficient criterion

For $s\in\mathcal S$ let

$$R_F^2(s)=\bigcup_{r\in R_F(s)}R_F(r),\qquad K_F(s)=\bigcup_{u\in R_F^2(s)}U_F(u).$$

**Proposition.** For every permitted frame table $F$, every $s\in\mathcal S$, and every known inverse-closed seed subset $B\subseteq P_0(F)$, if $K_F(s)\subseteq B$, the necessary C1 closure condition fails; consequently exact C1 fails for that table.

**Proof.** Assume an inverse-closed language $Q\supseteq P_0(F)$ satisfying the necessary C1 implication for every genuine touching parent pose: if $D_F(G,T)\subseteq Q$, then $T\in2\mathbb Z^4$ and $(G,T/2)\in Q$. For each $u\in R_F^2(s)$, the hypothesis gives $D_F(p_4(u))=U_F(u)\subseteq B\subseteq Q$. The even-step implication forces all $p_2(u)\in Q$. For every $r\in R_F(s)$, the actual requirements of $p_2(r)$ are the $p_2(u)$ for $u\in R_F(r)\subseteq R_F^2(s)$. Thus the second even step forces all $p_1(r)\in Q$. These are exactly the requirements of genuine parent $p_1(s)$. Its shift $e_a$ has an odd coordinate, contradicting the necessary implication. The offset $e_a/2$ is not integer-registered. QED.

This is sufficient, not a necessary condition for C1 failure. Other valid implications, seed levels, parent rotations, or already admitted intermediate contacts may force an odd offset even if $K_F(s)\not\subseteq B$. In particular, a failed prerequisite provides a specific missing zero-translation contact for this proof, **not** a C1 survivor or pass.

## 4. Exact relation to the saved 19-pose guards

Write $W_F=\bigcup_{u\in\mathcal S}U_F(u)$. The first round of the [saved 19-pose guard](four-contact-guard-fiber.md) is exactly all twelve poses $p_4(u)$. Therefore the assertion that all of these first-round configurations are immediately admitted from a seed language $B$ is precisely $W_F\subseteq B$.

If this holds, their aligned consequents include every $p_2(u)$, hence the actual prerequisites of *every* $p_2(r)$ are admitted. The seven selected second-round configurations in the saved schedule suffice for its selected terminal; on all 768 saved tables we independently checked that the seven include $\{p_2(r):r\in R_F(s)\}$. Thus for these selected schedules:

- the original two-round guard condition from $B$ is equivalent to $W_F\subseteq B$ (all twelve first-round guards; the rest follows);
- the compact criterion needs only $K_F(s)\subseteq B$, and $K_F(s)\subseteq W_F$ identically;
- for arbitrary frame tables the original seven-pose terminal schedule need not cover $R_F(s)$, and no such coverage is assumed by the new criterion.

Both conditions are true with the **exact level-three seed language $B=L_3(F)$** on all saved source and reflected tables, as checked below. They coincide in truth value there, but are **not equivalent as seed predicates**. The following is a strict counterexample on a valid inverse-closed subset of an actual saved seed language, not an assertion of a different exact $L_3$ table.

### Strictness and broken-seed example

Use the saved source table `f04b8f0687c7096904ee79587a130656433876adf3c7f9c992a0c28befc64264`, stratum (identity, singleton slots 5 and 1), free-domain index 0. For $s=(0,1)$:

$$R_F(s)=\{(0,1),(0,2),(0,3)\},$$
$$R_F^2(s)=\{(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)\}.$$

Here $K_F(s)$ has 26 contacts, $W_F$ has 35. Remove the contact with signed one-based axes $(-3,2,1,4)$ and zero translation, and its inverse $(3,2,-1,4)$, from the actual $L_3$. The resulting inverse-closed $B'$ still contains $K_F(s)$, so the compact proof replays. But $U_F(1,0)$ is no longer contained in $B'$, so the required all-twelve first round of the old guard fails. This is a counterexample to equivalence of the two *initial-seed predicates*. It does not say the full exact seed language of this table fails the old guard, nor does it rule out any other valid proof from $B'$.

As a deliberate negative control, instead remove $(-4,2,3,1)$ at zero translation and its inverse $(4,2,3,-1)$. The compact criterion for the selected state now fails because $U_F(0,2)$ is missing a required contact, and the direct 4→2→1 replay rejects starting from that reduced seed. No claim about other terminal states, or about C1 being possible, follows. The explicit seed sets and failures are in [strictness-and-broken.json](../evidence/twelve-state-criterion/strictness-and-broken.json).

## 5. Bounded comparison and independent controls

Inputs are **only** the previously proved 384-table source and its disjoint 384-table [reflected image](coordinate-conjugation-transport.md). The formula script reads the source proof's exact level-three seed guards; reflected seeds are the conjugate images of those guards. It computes $R,U,K,W$ by the formulas, checks all twelve terminal states, and records the exact compact prerequisite set for the previously selected terminal. It verifies that the old first round is the entire twelve-state pool, and that its seven second-round configurations cover each selected $R_F(s)$. It does not rerun a generic closure or extend the family.

Independent checker reconstructs all 768 actual $L_3$ seed sets directly, verifies each of the 36 geometric parent requirements (12 states × 3 shifts) against the closed formulas at every saved parameter point, and confirms the old and compact seed predicates. It uses independent frame construction, cell-occupancy and relative-pose arithmetic from the earlier independent guard verifier (not the formula generator or search finder). The model and formal necessary C1 implication are shared dependencies. Small independent closed-interval tests for states (0,1) and (2,0) confirmed 16, 32 and 64 unit panels, four, four and eight owner pairs respectively, and no volumetric overlaps. Four positive controls materialized actual level-three patches and replayed the compact 4→2→1 schedule from $K$ alone, checking every actual dependency; the two deliberately reduced-seed examples above passed their expected tests.

| Exact comparison | Count |
|---|---:|
| Saved source | 384 |
| Saved reflected | 384 |
| Both exact $L_3$ predicates true (selected terminal) | 768 |
| Compact criterion true for **every** ordered state | 768 |
| $K_F(s)$ is a strict subset of $W_F$ for selected terminal | 766 |
| $K_F(s)=W_F$ | 2 |
| New tables/exclusions from this exercise | 0 |

For the previously selected terminals $|R_F(s)|$ is 3 or 4, and $|R_F^2(s)|$ is 6–9. The local schedules have 9–13 aligned steps before the odd parent, rather than 19. No minimality is asserted. Across the saved tables, the compact seed set has 18–41 distinct contacts; the full twelve-state first-round seed set has 24–48. These are finite recorded observations, not asserted universal ranges for other families. The all-twelve terminal conclusion for these saved tables follows deductively from verified $W_F\subseteq L_3$ and $K_F(s)\subseteq W_F$ for every $s$.

Cumulative distinct C1 exclusions remain **167,836**; **1,822,820** unclassified. No new global result, no full exact C1 pass or tiling claim.

## 6. Reproduce and next direction

From repository root, standard-library Python 3.10+:

```bash
python3 experiments/twelve_state_criterion.py
python3 experiments/verify_twelve_state_criterion.py
```

Artifacts:
- [Per-table compact proof prerequisites](../evidence/twelve-state-criterion/per-table.jsonl), [summary](../evidence/twelve-state-criterion/summary.json).
- [Strictness and missing-seed controls](../evidence/twelve-state-criterion/strictness-and-broken.json).
- [Formula log](../evidence/twelve-state-criterion/formula.log), [independent check](../evidence/twelve-state-criterion/independent-check.json), [verification log](../evidence/twelve-state-criterion/verify.log), [digests](../evidence/twelve-state-criterion/digests.json).

**Most promising next step:** algebraically describe the appearance of *zero-translation* contacts in $L_2$ or $L_3$. For actual level-three addresses $(i,j,k)$ the child pose is

$$\big(h_i h_j h_k,\quad 4\tau_i+2h_i\tau_j+h_i h_j\tau_k\big).$$

A zero-translation contact between two such poses requires equality of these integer anchor expressions, exact relative rotation, and actual panel touch. These are finite equations in the frame representatives. Extract address witnesses for the small sets $K_F(s)$, and seek guarded algebraic equalities of those anchor/rotation expressions that hold on wider parameter fibers. This now targets only a compact set of zero-translation seeds, rather than searching parent placements or whole closures. An initial bounded exercise could extract shared address identities from the saved certificates; if they fail uniformly, isolate the specific frame variable/seed obstruction before any new family test. This is a proposed step, not a conjecture proved here.
