# Algebraic classification of the 80 saved address-witness records

26 December 2026. Scope is exactly the [one-variable, twelve-choice variation](address-variation-witnesses.md): fixed baseline, only adjacent weight-two orbit representative $p=\pi_{0011}$ varies over the twelve even permutations. No new table, address pair, frame variation, or closure search. **35 of the 80 records are uniform algebraic identities, covering 234 of the 292 assigned obligations.** The other 45 have exact finite frame guards; on the declared domain these frame guards already imply their anchor conditions. The entire original cover remains valid.

## 1. A reusable word-and-vector representation

Retain the precise model, signed-row action and child numbering of the address proof. Write $X$ for the unsigned permutation matrix with row tuple $p$. At every vertex in the varying orbit, $v=\sigma^k0011$, let $C_k$ be the coordinate-permutation matrix sending $e_i$ to $e_{i+k}$ (indices modulo four). The frame is

$$h_v(X)=D_v C_k X C_k^{-1}.$$

The other child frames and all child translations are constant under the specified variation. The symbol $X$ is an even unsigned permutation; the signed-frame parity conditions and fixed-orbit equations remain those of the earlier manifest.

For address $\alpha=(i_1,\ldots,i_m)$ define the matrix word $H_\alpha(X)=h_{i_1}\cdots h_{i_m}$ and vector expression

$$T_\alpha(X)=\sum_{r=1}^m 2^{m-r}\,h_{i_1}\cdots h_{i_{r-1}}\tau_{i_r}.$$

For obligation $(s,v)$, $s=(a,b)$, let $w=v\oplus e_a$ and $g(X)=\pi_v(X)^{-1}E_b\pi_w(X)$. For each selected address pair $(\alpha,\beta)$ form two exact residual expressions:

$$D(X)=T_\alpha(X)-T_\beta(X),\qquad R(X)=H_\alpha(X)^{-1}H_\beta(X)g(X)^{-1}.$$

The guard is $D(X)=0\land R(X)=I$ with the obligation active, namely $s\in R_F^2(0,1)$ from the twelve-state prerequisite. The context fixes $v_a=v_b=0$ and uses one orientation per pair (the inverse is automatic). Because $g$ has exactly one negative row, these two equalities give a genuine panel contact between distinct addresses. This relies on the equal-anchor, closed-unit-chair geometry already proved; no global tiling assumption.

Symbolic normalization multiplies consecutive known signed matrices, drops identities, cancels neighboring $XX^{-1}$ or $X^{-1}X$, and combines vector terms with identical matrix words. Known rightmost matrices can be absorbed into their vector operands, and an unsigned $X^{\pm1}$ fixes a vector with all four entries equal. Therefore an empty normalized $D$ and $R$ is an *algebraic identity* under the stated variable and fixed-frame hypotheses, not a conclusion inferred from successful slots. The normalizer is not asserted to be complete for group-word identities.

## 2. Complete accounting and four templates

Index a witness record by **obligation index.witness index**, zero-based in the saved ordered input. There are 80 records, representing 63 distinct ordered address pairs; the same pair may certify different state/outer-index obligations. The active obligation instances are disjointly assigned by the original cover, so the last column counts each of the 292 exactly once.

| Template | Symbolic condition | Records | Distinct keys (overlap allowed) | Assigned instances |
|---|---|---:|---:|---:|
| Constant identity | No variable address factor; constant equal anchors and correct relative frame | 23 | 23 | 145 |
| Fixed-anchor final-factor identity | Variable occurs only in final address frame; $D\equiv0$, reduced $R\equiv I$ | 12 | 12 | 89 |
| Fixed-anchor guarded frame | Individually constant equal anchors, nontrivial equation $R(X)=I$ | 23 | 10 | 29 |
| Guarded anchor and frame | Nontrivial $D(X)=0$ and $R(X)=I$ | 22 | 8 | 29 |
| **Total** | | **80** | **48 union** | **292** |

The first two rows are uniform algebraic proofs under the fixed-frame hypotheses, irrespective of which even $p$ is chosen. The last two are finite guarded equations whose truth depends on $p$. The exact record partitions are:

- **Constant:** 0.0, 2.0, 4.0, 7.0, 8.0, 9.0, 13.0, 16.0, 17.0, 20.0, 23.0, 24.0, 27.0, 28.0, 30.0, 32.0, 34.0, 36.0, 38.0, 40.0, 43.0, 44.0, 45.0.
- **Final factor:** 1.0, 3.0, 5.0, 18.0, 19.0, 22.0, 26.0, 33.0, 35.0, 37.0, 39.0, 41.0.
- **Fixed-anchor guard:** 6.2, 6.5, 10.2, 10.3, 10.4, 10.5, 11.1, 11.2, 11.3, 11.4, 11.5, 11.6, 12.0, 15.0, 25.0, 25.1, 29.0, 29.1, 31.0, 31.1, 46.1, 47.0, 47.1.
- **Anchor/frame guard:** 6.0, 6.1, 6.3, 6.4, 6.6, 6.7, 10.0, 10.1, 10.6, 10.7, 11.0, 11.7, 11.8, 14.0, 21.0, 21.1, 21.2, 42.0, 42.1, 42.2, 46.0, 47.2.

[templates.json](../evidence/address-template-classification/templates.json) gives every record's actual addresses, state, outer vertex, words, both anchor expressions and residuals, full and active guards and assigned slots. [simplified-cover.json](../evidence/address-template-classification/simplified-cover.json) groups those records into all 48 obligation keys and lists every witness's covered and private slots. All 80 records are indispensable **within this saved pool**: each has an active slot no other stored witness for its obligation covers. This is not a global minimality theorem over potential addresses.

## 3. Representative identities, in full

### Constant template 0.0

State $(0,1)$ and outer vertex $v=0000$ give the target $\pi_{0000}^{-1}E_1\pi_{1000}$. The addresses $(1,8)$ and $(5,12)$ contain only invariant frames. The left anchor is $2\tau_1+h_1\tau_8=(0,4,4,4)$. The right is

$$2\tau_5+h_5\tau_{12}=(0,8,0,0)+(0,-4,4,4)=(0,4,4,4).$$

The two frame products are $(1,-2,-4,-3)$ and $(2,4,-3,-1)$ in signed one-based row notation. Taking the relative product gives $(2,-4,1,3)=\pi_{0000}^{-1}E_1\pi_{1000}$. All these equalities use only the declared fixed frames, not a value of $X$.

### Final-factor template 1.0

State $(0,1)$ and $v=0001$, $w=1001$ require $g=\pi_v^{-1}E_1\pi_w(X)$. The two addresses are $(2,8,11)$ and $(6,8,10)$. Their anchor terms are:

| | Left | Right |
|---|---|---|
| $4\tau_i$ | (0,0,0,16) | (0,16,0,16) |
| $2h_i\tau_j$ | (0,8,8,-8) | (0,-8,8,-8) |
| $h_i h_j\tau_k$ | (4,0,-4,0) | (4,0,-4,0) |
| **sum** | **(4,8,4,8)** | **(4,8,4,8)** |

Only the final factor on the right is variable, and a level-three anchor does not depend on that final child's rotation. In matrix-word notation the frame products and obligation reduce to

$$H_L=(-1,-2,3,4),\quad H_R=CXB,\quad g=DXB,$$

where $C=(-4,1,3,2)$, $D=(4,-1,3,2)$, $B=(2,3,4,1)$. Multiplying the fixed factors gives $H_L^{-1}C=D$. Thus $H_L^{-1}H_R=DXB=g$ identically, including when the target frame changes with $p$. This proves the template with no enumeration of $p$ used in the identity; the active-obligation and allowed-frame hypotheses specify the instances it covers. The same final-factor reasoning is valid more generally whenever anchors are independently equal and the shared variable suffix cancels (for one-sided or appropriately matching variable factors). The artifact contains the actual reductions for all 12 records, not merely resemblance to this example.

### Fixed-anchor guarded frame 15.0

The addresses $(1,3),(3,5)$ both have anchor $(0,0,4,0)$ with fixed frames. The relative-frame residual is $R(X)=(2,1,4,3)X$. Consequently the frame equation holds **if and only if** $X=(2,1,4,3)$, which corresponds to zero-based $p=(1,0,3,2)$ (slot 3). This obligation is active only at slot 3, so its simplified *active* guard is true. That is a domain-conditioned proof, not a uniform frame identity.

### Guarded-anchor example 6.1 (the previous broken witness)

Addresses $(9,11),(10,11)$ for state $(0,2)$ and $v=0100$ have anchors

$$T_L=(8,0,4,4),\quad T_R=(8,0,0,8)+C_aX(0,4,0,4),$$

where $C_a=(-4,1,2,-3)$. Equality reduces to

$$X(0,4,0,4)=(0,4,4,0).$$

Equivalently $p(0),p(3)\in\{0,2\}$ and $p(1),p(2)\in\{1,3\}$. Among the even permutations, exactly two remain: slots 2 and 7, $p=(0,3,1,2)$ or $(2,1,3,0)$.

The residual word is $A X C X^{-1} B$ with $A=(-2,4,3,1)$, $C=(4,-1,2,-3)$, $B=(-3,4,2,1)$. Its identity is equivalent to

$$X C X^{-1}=A^{-1}B^{-1}=(2,-4,-1,3).$$

The row-sign constraints of $XC=(A^{-1}B^{-1})X$ give the same partition of images above; checking the column equations on its two even solutions verifies both. Thus this guard is exactly $(p(0)=0\land p(1)=3)\lor(p(0)=2\land p(1)=1)$ in the declared domain. The guard itself is the precise persistence hypothesis.

At slot 0 the identity permutation fails it: the independent actual anchors are $(8,0,4,4)$ and $(4,0,4,8)$, giving nonzero relative translation instead of the required zero contact. A different saved witness covers this slot (record 6.2, addresses (0,1,6),(1,14,7)); this is not a missing compact seed or a C1 survivor.

## 4. Simplification of the conditional alternatives

The 45 nonidentity residual frame words fall into 16 single-variable assignment equations, 21 signed conjugacy equations, 3 twisted-square equations, 3 three-variable-factor words and 2 four-variable-factor words. These are exact matrix equations before any finite-domain simplification.

- $A X^\epsilon B=I$ determines $X^\epsilon=A^{-1}B^{-1}$; a valid solution must be even and unsigned.
- $A X^\epsilon C X^{-\epsilon}B=I$ reduces to signed conjugacy $X^\epsilon C X^{-\epsilon}=A^{-1}B^{-1}$. For $X$ unsigned with row permutation $p$, the equation $XC=DX$ is precisely the row-by-row conditions $\operatorname{sgn} C_{p(i)}=\operatorname{sgn}D_i$ and $|C_{p(i)}|-1=p(|D_i|-1)$ in signed one-based row encoding. The $X^{-1}$ version interchanges the roles of the two signed matrices.
- $A X^\epsilon C X^\epsilon B=I$ reduces to $(X^\epsilon C)^2=(A^{-1}B^{-1})C$, with invertible constants. Longer words retain their actual factors.

For the finite declared even-permutation domain, evaluate these equations exactly and encode their solution guards using coordinate predicates $p(i)=j$ or $p(i)\ne j$. The independent check establishes a useful redundancy: **for every one of the 22 nonconstant-anchor records, the frame equation implies its anchor equality at all twelve admissible values.** This is a finite-domain implication, not a generic theorem for any substitution or any larger permutation domain. It lets us use the exact frame guard alone here.

The 45 full-domain guards select 31 singleton sets, 13 two-value sets and one three-value set. Each exact guard is stored as a DNF of conjunctions of at most two coordinate literals per term, minimizing total literals then number of terms within that chosen language (two coordinate images determine a unique even permutation on four letters). The full-domain expressions use 1, 2 or 4 literals in respectively 1, 32 and 12 records. On an obligation's active domain (the inactive values are explicitly don't-care), the same guards simplify to 0, 1, 2 or 4 literals in respectively 3, 17, 15 and 10 records. A zero-literal active guard is not a uniform algebraic identity.

The ten multi-witness keys are 6, 10, 11, 21, 25, 29, 31, 42, 46, 47. Their records, disjoint assigned slot sets and private slots are in [simplified-cover.json](../evidence/address-template-classification/simplified-cover.json). In particular, keys 6, 10 and 11 each have all 12 slots active and need 8, 8 and 9 saved address alternatives respectively. They account for 25 of the 45 guarded records and 36 active instances. The remaining seven multi-witness keys use shorter active-context tests; e.g., key 25 (active slots 3,6,11) is covered by the two mutually complementary predicates $p(0)\ne2$ and $p(0)=2$, **only under that active-domain hypothesis**. No witness guard is removed because all records have private active slots in the saved pool.

## 5. Independent verification and scope

The verifier imports only the earlier independent direct patch geometry utilities, not the symbolic classifier or address generator. It reconstructs all twelve declared frames and materializes the actual 256- and 4,096-chair patches. For **every** saved record at **every** slot (960 checks), even when inactive, it compares the symbolic left/right frames, anchors, target and residuals to the actual placed poses, tests genuine adjacent unit cells and confirms the full-domain simplified DNF exactly. On active slots it additionally checks the shorter DNF, all 292 assigned cover instances, full union coverage of the 48 keys, and private slots for all 80 records. The broken-anchor slot 0 of record 6.1 is independently rejected and the cover still succeeds through its saved replacement.

Uniform matrix-word identities in sections 1–3 are algebraic proofs under their explicit fixed-frame conditions. The exact class accounting, simplified conditional formulas and frame-implies-anchor redundancy over the even-permutation domain are finite exhaustive results, separately checked against actual geometry. The checker does not turn a failed guard into a C1 survivor. This is a documentation/classification pass over known C1 exclusions; **zero new candidate tables or exclusions**, no widening, and no full closure scan. The cumulative count remains 167,846 conditional C1 exclusions and 1,822,810 unclassified. No C1 pass, tiling theorem or global nonexistence claim follows.

## 6. Reproduce and next direction

From repository root, standard-library Python 3.10+:

```bash
python3 experiments/classify_address_templates.py
python3 experiments/verify_address_templates.py
```

- [All 80 expressions and exact guard formulas](../evidence/address-template-classification/templates.json)
- [Complete 48-key simplified cover and private slots](../evidence/address-template-classification/simplified-cover.json)
- [Counts](../evidence/address-template-classification/summary.json), [independent geometry/guard check](../evidence/address-template-classification/independent-check.json)
- [Classification log](../evidence/address-template-classification/classify.log), [independent verifier log](../evidence/address-template-classification/verify.log), [digests](../evidence/address-template-classification/digests.json)

**Most promising next step:** concentrate on the three all-twelve guarded keys 6, 10 and 11 rather than widening the variable domain. Seek *permutation-indexed address recipes* for their 25 alternatives: express the selected address indices directly in terms of $p(i)$ and its inverse, then prove common anchor/frame identities for those recipes. An invariant fixed address is not required; a parameter-dependent but algebraically specified address may eliminate a large part of the guard table. If it fails, retain the specific residual word or anchor equation as the obstruction. This targets nearly 56% of the remaining guarded records and gives a structural test before freeing a second orbit. No such recipe or wider theorem is claimed yet.
