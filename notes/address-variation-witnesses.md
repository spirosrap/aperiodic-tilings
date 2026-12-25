# Finite-address zero-translation seed proof for one representative variation

26 December 2026. **Result:** the [compact twelve-state criterion](twelve-state-prerequisite.md) holds for every one of 12 values of a single adjacent weight-two orbit representative with all other free variables fixed. This is an exhaustive finite address-certificate proof on that one-dimensional discrete fiber, not a new closure scan. Ten of the tables were previously unclassified. The other two were already excluded. There is a concrete shared-address failure when the variable changes, but replacement witnesses exist. Two choices need a level-three contact absent at level two.

## 1. Exact domain, selected before testing

Start at the saved representative `f04b8f0687c7096904ee79587a130656433876adf3c7f9c992a0c28befc64264` from the [previous compact seed example](twelve-state-prerequisite.md#strictness-and-broken-seed-example). It lies in the identity outer-zero branch with singleton slots (5,1), free alternating/triple parameter index 0. Keep the terminal state $s=(0,1)$. In zero-based permutation tuple notation, retain these values:

| Variable | Fixed value |
|---|---|
| translated central frame and outer-zero frame | identity |
| retained singleton $e_3$ | (0,1,3,2), with $e_1$ its conjugate by $\sigma^2$ |
| independent singleton $e_0$ | (1,3,0,2) |
| independent singleton $e_2$ | (0,2,1,3) |
| alternating weight-two representative 0101 | (0,1,2,3) |
| triple representative 0111 | (0,1,3,2) |

Let $p=\pi_{0011}$ vary over the twelve even permutations in lexicographic order. This is **one representative variable**, not one independent child: the other three frames in that adjacent orbit are induced by cyclic conjugacy. The baseline is slot 2, $p=(0,3,1,2)$. All other constraints of the larger family are retained. The [manifest](../evidence/address-variation/manifest.json) freezes the twelve choices and baseline hash. There are exactly 12 distinct labelled tables because $\pi_{0011}$ is recoverable from each. No new free variable, random sample or generic C1 closure is considered.

## 2. Address equations and exact geometric condition

In the established full-frame homochiral registered model, let $a_i=(h_i,\tau_i)$ denote the 16 reference children (index 0 translated center; 1–15 outer vertices in lexicographic order), with $C$ the 15-unit-cell chair. For a depth-$m$ substitution address $\alpha=(i_1,\ldots,i_m)$, repeatedly subdivide in the parent frame. Define

$$H_\alpha=h_{i_1}\cdots h_{i_m},\qquad
T_\alpha=\sum_{r=1}^m 2^{m-r}\,h_{i_1}\cdots h_{i_{r-1}}\tau_{i_r}.$$

For $m=2$ this is $2\tau_i+h_i\tau_j$; for $m=3$ it is $4\tau_i+2h_i\tau_j+h_i h_j\tau_k$. The relative pose of address $\beta$ from $\alpha$ is

$$\rho(\alpha,\beta)=(H_\alpha^{-1}H_\beta,\ H_\alpha^{-1}(T_\beta-T_\alpha)).$$

Therefore for a desired zero-translation seed $q=(g,0)$, a pair of distinct addresses at the same depth realizes $q$ if and only if

$$T_\alpha=T_\beta,\qquad H_\beta=H_\alpha g,$$

**and** the relative shapes genuinely panel-touch without overlapping interiors.

In this special registered chair at zero translation, the geometric part reduces exactly to one negative row in the signed permutation $g$. If there are none, both chairs contain the unit origin cube and overlap. If at least two rows are negative, their intersection lies in at least two coordinate hyperplanes and cannot share a codimension-one panel. If exactly one row is negative, the interiors lie on opposite sides of that coordinate hyperplane and their respective origin unit cubes share a full unit panel. The actual relative frames are proper rotations (a single sign flip is matched by odd permutation parity). This is a proof of the geometric test, not a tolerance test or a picture-based guess.

Consequently a zero-translation unit contact belongs to $L_m(F)$ exactly when such an address pair exists in the finite level-$m$ patch. The proof does not require globally extendable tilings.

### Connection to the compact seed

Recall the exact local definitions from the [twelve-state proof](twelve-state-prerequisite.md):

$$R_F(a,b)=\{(\pi_v(a),\pi_v(b)):v_a=v_b=0\},$$

and for $u=(a,b)$ the eight required seed rotations of the $4e_a$ parent (with duplicates removed) are

$$g_{F,u,v}=\pi_v^{-1}E_b\pi_{v\oplus e_a},\quad v_b=0,$$

where $E_b$ flips axis b. The compact seed $K_F(s)$ is the union of these zero-translation contacts for $u\in R_F^2(s)$. It suffices to show the requirements for $v_a=v_b=0$ (four oriented flip pairs per state) and their inverses. Swapping the two addresses supplies the inverse; no missing inverse is silently assumed.

There are two exact layers of dependence on $p$:

1. State $u$ must be active, i.e. $u\in R_F^2(s)$.
2. For any fixed candidate address pair $(\alpha,\beta)$ chosen to realize $(g_{F,u,v},0)$, its **persistence guard** is
   $$\{p:\ u\in R_F^2(s),\ T_\alpha(p)=T_\beta(p),\ H_\beta(p)=H_\alpha(p)g_{F,u,v}(p)\}.$$
   The desired relative rotation has exactly one negative row by construction, as it is a single flip conjugated on either side by unsigned permutation matrices. Thus the two equations imply actual panel touch.

The certificate lists explicit witness pairs, their exact active-slot guards, common anchors and relative frames on every covered slot. For each active obligation, the union of its witness guards covers all its active values of the variable. This finite-domain cover is the proof of $K_F(s)\subseteq L_3(F)\subseteq P_0(F)$; the compact criterion then contradicts C1. We establish every guard by exact algebra over the 12 values and independently check the actual panels in materialized patches. We do not claim that these guards hold when any other fixed variable is changed.

## 3. Explicit shared address identities

Indices are central-first, then lexicographic outer vertices (1=0000, 2=0001, 3=0010, 4=0011, 5=0100, 6=0101, 7=0110, 8=0111, 9=1000, 10=1001, 11=1010, 12=1011, 13=1100, 14=1101, 15=1110).

**A constant $L_2$ identity.** For active state $(0,1)$ and outer $v=0000$, the pair $(1,8),(5,12)$ has common anchor $(0,4,4,4)$. Their relative frame in signed one-based row notation is $(2,-4,1,3)$, precisely $\pi_{0000}^{-1}E_1\pi_{1000}$. Every frame and anchor used here is independent of the varied weight-two representative. This same pair works for all 12 slots.

**A genuinely parametric $L_3$ identity.** For active state $(0,1)$, $v=0001$, $w=1001$, addresses

$$\alpha=(2,8,11),\qquad \beta=(6,8,10)$$

have respectively the following three anchor terms:

| Term | $\alpha$ | $\beta$ |
|---|---|---|
| $4\tau_i$ | (0,0,0,16) | (0,16,0,16) |
| $2h_i\tau_j$ | (0,8,8,-8) | (0,-8,8,-8) |
| $h_i h_j\tau_k$ | (4,0,-4,0) | (4,0,-4,0) |

Both total $(4,8,4,8)$ for **every** allowed $p$. The variable frame occurs only in the last factor $h_{10}=D_w\pi_w(p)$ of $H_\beta$ and hence cannot change either anchor. Using the fixed preceding frames,

$$H_\alpha^{-1}h_6h_8D_w=\pi_v^{-1}E_1=(1,-2,4,3)$$

in signed-row notation. Multiplying by the last variable factor $\pi_w(p)$ proves $H_\alpha^{-1}H_\beta(p)=\pi_v^{-1}E_1\pi_w(p)$ for all 12 values, not just the baseline. The required frame genuinely changes across all 12 choices, but this same address pair realizes every one. For example, slot 0 gives $(1,-2,4,3)$ and baseline slot 2 gives $(4,-2,3,1)$, both at zero translation. The fixed coefficients and anchors are explicit in the saved evaluations. This is a reusable symbolic pattern: a varying frame confined to the final address factor can preserve anchor equality while its permutation is carried algebraically into the required relative frame.

**A level-three-only prerequisite.** The shared pair $(1,8,2),(2,8,3)$ has common anchor $(0,8,4,8)$ and relative pose $((1,3,2,-4),0)$. It realizes the requirement for state $(0,3)$ and $v=0010$ for every slot. In slots 1 and 5, this contact is required but absent from the *entire* level-two patch, as both independent enumerations verify. It is present at level three. Thus using only $L_2$ for the compact criterion on those two variants would miss a genuinely required seed; it is not a C1 survivor test.

The complete certificate has 48 distinct state/outer-index obligation keys and 292 active (obligation, variable-slot) instances. An address-pair guard cover needs 80 selected witnesses (58 level-two, 22 level-three), not claimed minimal. Of the 48 obligation keys, 38 have a single pair covering every active slot, and 13 have one pair covering all twelve slots. The other ten need multiple selected address pairs. [All explicit addresses, guard slots, evaluated anchors and relative frames](../evidence/address-variation/address-guards.json) are supplied.

## 4. Concrete broken premise and replacement

The saved baseline slot 2 has active state $(0,2)$ and $v=0100$. Addresses $(9,11),(10,11)$ share anchor $(8,0,4,4)$ and the actual relative pose is $((1,4,-3,2),0)$, with adjacent lower cells $(7,0,3,3)$ and $(7,0,3,4)$.

Deliberately reuse that pair at slot 0, changing $\pi_{0011}$ to identity. The left anchor stays $(8,0,4,4)$, but the right anchor becomes $(4,0,4,8)$. The actual relative pose is $((3,-1,4,2),(0,4,-4,0))$, so the anchor equality is false. It is not a witness for the new required zero-translation pose $((2,1,-3,4),0)$. That is a concrete failure of the *address premise*, not of the exact compact criterion.

A replacement level-three pair $(0,1,6),(1,14,7)$ realizes the required pose, verified independently from the materialized patch, with adjacent lower cells $(4,7,4,7)$ and $(4,7,3,7)$. The old address guard is restricted to slots {2,7} where that obligation is active, and the replacement guard includes slots {0,8}. See [broken-address.json](../evidence/address-variation/broken-address.json) and the [independent geometry check](../evidence/address-variation/independent-check.json).

## 5. Exact scope, independent checks, and counts

| Variable slot | Required distinct compact seed contacts | Actually in L2 | Actually in L3 |
|---:|---:|---:|---:|
| 0 | 15 | 15 | 15 |
| 1 | 24 | 23 | 24 |
| 2 (saved) | 26 | 26 | 26 |
| 3 | 24 | 24 | 24 |
| 4 | 30 | 30 | 30 |
| 5 | 24 | 23 | 24 |
| 6 | 31 | 31 | 31 |
| 7 | 25 | 25 | 25 |
| 8 | 19 | 19 | 19 |
| 9 | 31 | 31 | 31 |
| 10 | 27 | 27 | 27 |
| 11 | 26 | 26 | 26 |

Independent verification imports no address-equation generator or finder. It reconstructs the varying frames using modular coordinate-index arithmetic, materializes the actual 256-chair and 4,096-chair patches via recursive poses, maps every unit cell to its owner, and finds panel-touching pairs by neighboring cells. It verifies equality of the complete required $K$ sets against direct parent dependencies, every selected active guard (including false guards), all 292 active witnessed obligations, the two exact L2 omissions, and the positive/broken address examples with real cell panels. It replays the fixed short 4→2→1 compact implication for each of the twelve tables. The checker shares the registered mathematical model and the previously independent direct geometry/pose helpers, not the equation producer. No full or restricted C1 closure search was performed.

Thus a finite guard certificate proves C1 failure on the **whole specified one-variable domain**. Slots 0 and 2 had previously been excluded (prior pilot and guard study); the other ten are new off-half-turn IDs. The cumulative total is **167,846 distinct conditional C1 exclusions; 1,822,810 unclassified**. There are no inconclusive cases in this domain and no C1 passes. Table counts, the 13 universal address guards, cover size, and L2-only failures are exact finite observations restricted to this domain; the displayed parametric identities are analytic identities under their explicit fixed-frame hypotheses. No conclusion is made about arbitrary additional orbits, a physical realization, or global tile existence/nonexistence.

## 6. Reproduce and next direction

From repository root, standard-library Python 3.10+:

```bash
python3 experiments/address_variation_witnesses.py
python3 experiments/verify_address_variation.py
```

- [Manifest](../evidence/address-variation/manifest.json), [exact cases](../evidence/address-variation/cases.json), [summary](../evidence/address-variation/summary.json)
- [80 explicit shared/guarded witness pairs](../evidence/address-variation/address-guards.json), [broken and replacement](../evidence/address-variation/broken-address.json)
- [Independent cell checks](../evidence/address-variation/independent-check.json), [derive log](../evidence/address-variation/derive.log), [verify log](../evidence/address-variation/verify.log), [digests](../evidence/address-variation/digests.json)

**Most promising next step:** build a small library of symbolic address identities from the current cover, especially those whose only variable dependence is in the last rotation factor (so anchor equality is unaffected). Partition the remaining ten multi-witness keys by the exact earlier-factor anchor equations and relative-frame equations, simplify their guards, and try to prove those alternatives by permutation identities. This directly addresses which frame choices cause the seed contacts, rather than increasing the number of tested tables. Only after understanding these guards should we consider freeing a second representative on a predeclared finite domain; failure then identifies a particular missing address identity or seed, not a C1 survivor. No broader search is proposed for this turn.
