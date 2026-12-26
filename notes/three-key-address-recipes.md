# Permutation-indexed address recipes for keys 6, 10 and 11

26 December 2026. **Result:** the same twelve-choice slice admits four coordinate-image branches per key, each an algebraic vertex-selection rule with one final child recovered from anchor equality. All 36 active obligation instances have exact address witnesses; independent direct-patch and equation checks pass. There is **no unbranched rule in the explicitly bounded grammar defined below** at depth 2 or 3, even with the final digit inferred. This negative result was independently checked on the exact patch witness sets. It is not a no-contact or C1-survival result.

## 1. Exact scope and rule grammar

Use precisely the [one-variable address fiber](address-variation-witnesses.md): identity central and outer-zero frames, retained singleton $e_3=(0,1,3,2)$ with half-turn-induced $e_1$, singleton slots $(5,1)$ at $e_0,e_2$, fixed alternating representative $I$, fixed triple representative $(0,1,3,2)$; only $p=\pi_{0011}$ and its cyclic conjugates vary over the twelve **even** permutations. State and outer vertex are fixed for each key:

| Key | State | Outer vertex |
|---|---|---|
| 6 | (0,2) | 0100 |
| 10 | (0,3) | 0100 |
| 11 | (0,3) | 0110 |

All three keys are active in every member of this slice. Their target relative frame is $g_F=\pi_v^{-1}E_b\pi_{v\oplus e_a}$ with zero translation, as in the compact seed proof. Addresses use the earlier central-first child numbering: central is 0, an outer bit vector $v$ has index $1+\operatorname{binary}(v)$ (1111 would be invalid index 16).

Define $g\cdot v$ as coordinate pushforward, $(g\cdot v)_{g(i)}=v_i$. The formula grammar for each explicitly selected address digit is:

- a constant legal child index $c\in\{0,\ldots,15\}$;
- $V_\epsilon(B,v,c)(p)=1+\operatorname{binary}\big(c\mathbin{\mathrm{xor}} B\cdot(p^\epsilon\cdot v)\big)$, where $\epsilon=\pm1$, $B\in S_4$, $v$ is a fixed nondeleted outer bit vector, and $c$ is a fixed four-bit mask. An output of 16 is invalid.

These are actual permutation-dependent bit-vector formulas, not a mapping of twelve slot labels to addresses. Choose one last digit (left or right) to **infer** from the anchor equation. We permit depth 2 or 3, same depth on both sides. The unbranched grammar has 5,393 distinct digit-function signatures over the twelve values (including functions that would be invalid at a particular value). No other function class or depth is ruled out.

## 2. Anchor-matched last digit and angular equation

For a depth-$m$ address $\alpha$ let $H_\alpha,T_\alpha$ be the exact frame product and scaled anchor sum from the [address-level proof](address-variation-witnesses.md). If the missing last child is on the right, denote its prefix by $\beta'$ of depth $m-1$. The anchor equation is

$$T_\beta=2T_{\beta'}+H_{\beta'}\tau_j=T_\alpha.$$

Hence the missing child is selected by

$$\tau_j=H_{\beta'}^{-1}(T_\alpha-2T_{\beta'}),\qquad j=\tau^{-1}(\tau_j).$$

Here $\tau^{-1}$ is a partial function: it maps $\mathbf1$ to central index 0 and $4v$ to outer index $1+\operatorname{binary}(v)$ for a nondeleted $v$. All these translations are distinct. If the inferred digit is on the left, exchange left and right. Thus anchor equality is guaranteed **by construction if and only if the inferred translation is valid**, while the remaining required frame equation is

$$H_\beta=H_\alpha g_F.$$

In addition, the two addresses must be distinct; $g_F$ has one negative signed row since it is one sign flip flanked by unsigned permutations. Therefore equal anchors and the required relative frame imply genuine panel touch without interior overlap in this model. This exact proof of the selector equations holds without sampling. Legal inferred translations and frame identity of each *particular* proposed branch still require proof under its predicate.

## 3. Explicit selection rules

Select a branch by one coordinate image $p(a)=j$ (key-dependent $a$). A branch prescribes all but one final digit in the left/right address by constants and $V$ formulas, then solves the anchor equation above. Each branch predicate includes the global hypothesis that $p$ is an even permutation, hence contains exactly three choices: if $p_0$ is any even solution of $p_0(a)=j$, the others are $p_0\circ r$ and $p_0\circ r^2$, where $r$ cycles the three complementary domain coordinates. We must not extend a formula outside its declared branch without checking it.

In the table, $V^\epsilon(B;v;c)$ uses zero-based permutation strings for $B$, bit strings for $v,c$, omits $c$ when zero, and $*$ denotes the one inferred final digit. These are the actual complete recipes, not just examples.

| Key | Branch | Slots | Left address | Right address |
|---|---|---|---|---|
| 6 | p(1)=0 | 3,6,9 | `3, 11, 14` | `7, V+(3012;0110), *` |
| 6 | p(1)=1 | 0,7,10 | `8, 3, 3` | `7, V+(1023;0001), *` |
| 6 | p(1)=2 | 1,4,11 | `9, 11, *` | `10, V+(0132;1100), V+(1302;0011;1110)` |
| 6 | p(1)=3 | 2,5,8 | `V+(0231;0001), V+(1320;0111), *` | `1, 12, V+(0213;0010;0100)` |
| 10 | p(3)=0 | 5,7,11 | `1, V+(2013;0011), V+(0123;1000)` | `3, V+(1023;0011), *` |
| 10 | p(3)=1 | 1,8,9 | `15, 9, 9` | `7, V+(1023;1000), *` |
| 10 | p(3)=2 | 2,3,10 | `V−(0123;1100), *` | `V+(0123;1101), V+(0213;1101)` |
| 10 | p(3)=3 | 0,4,6 | `2, 14, *` | `4, 15, V+(0132;0010;1001)` |
| 11 | p(3)=0 | 5,7,11 | `4, V+(0123;1000), *` | `12, 2, 2` |
| 11 | p(3)=1 | 1,8,9 | `V+(0213;0100), *` | `V+(0213;0100;0001), 14` |
| 11 | p(3)=2 | 2,3,10 | `5, 10, *` | `6, 6, V−(0123;0100;0110)` |
| 11 | p(3)=3 | 0,4,6 | `4, V+(0123;0011), *` | `2, 4, V+(0123;0100;0110)` |

### Uniform branch argument and exact limits

Given a branch, substitute $p=p_0\circ r^k$, $k=0,1,2$, in its vertex formulas and in the frame-table equations. The equal-anchor inversion gives a legal final child in each factor of this three-element parameter domain. The matrix residual $H_\alpha^{-1}H_\beta g_F^{-1}$ is the identity in every factor. Because those three permutations exhaust the branch, these are exact identities of functions on that branch, not a sampled conjecture. The [equation certificate](../evidence/three-key-address-recipes/independent-equations.json) records for all 36 evaluations both anchors, both frames and $H_\alpha g_F$; all are equal as required. The full [selected formulas and witnesses](../evidence/three-key-address-recipes/selected-witnesses.json) record each inferred translation. In other words, the uniform conclusion is proved by finite exact algebra over the complete branch domains, not asserted as a free-variable matrix-word identity over other permutations.

Here is a less opaque algebraic derivation for the simplest branch, key 11, $p(3)=0$. Write $c=p(0)\in\{1,2,3\}$ and $\rho=(1\ 2\ 3)$. Parity forces $p(2)=\rho(c)$ and $p(1)=\rho^2(c)$. The rule prescribes the left prefix $(4,e_c)$ (outer singleton label $e_c$) and right address $(12,2,2)$. The axis notation here denotes a vertex label, to be converted to the child index by the binary rule. Its missing left last child can be derived without address search:

- right anchor is $(8,0,12,16)$, independent of $p$;
- $h_4=D_{0011}X$ and $Xe_{p(0)}=e_0$, so the left anchor before its last term is $4\tau_4+2h_4(4e_c)=(8,0,16,16)$;
- the three fixed singleton frames $h_{e_1}, h_{e_2}, h_{e_3}$ fix $e_{\rho(1)},e_{\rho(2)},e_{\rho(3)}$ respectively, and $h_4 e_{p(2)}=-e_2$. Therefore $h_4 h_{e_c}(4e_{\rho(c)})=-4e_2$, the exact required difference.

The inferred last vertex is consequently $e_{p(2)}$ for the whole branch. The resulting anchor is identically $(8,0,12,16)$, and the frame equation is

$$h_4 h_{e_c} h_{e_{\rho(c)}}g_F=h_{12}h_2h_2.$$

The fixed right frame is $(4,2,3,-1)$ in signed one-based row notation. The three parity-allowed values give:

| $c$ | Left frame | Required relative frame $g_F$ | Product |
|---|---|---|---|
| 1 | (-1,4,2,-3) | (-4,3,1,2) | (4,2,3,-1) |
| 2 | (-2,4,3,-1) | (1,-4,3,2) | (4,2,3,-1) |
| 3 | (-3,4,1,-2) | (3,1,-4,2) | (4,2,3,-1) |

This is a direct anchor derivation and exact matrix identity on the whole three-element branch, not a fixed-address lookup. For the other eleven branches the general last-digit inversion is the analytic anchor identity; legality of the inferred child and relative-frame identity are the complete finite branch equations checked independently in the certificate. No general algebraic proof over a broader parameter family is claimed.

## 4. Exact obstruction to a single unbranched recipe

Before choosing branches, the synthesis enumerates the exact zero-translation witness pairs at depths 2 and 3 **only in the same twelve tables**. For each depth and which final digit is inferred, it projects those address tuples to the remaining digits. For each digit the fixed grammar has finitely many signatures in the twelve slots. A complete constraint search requires the tuple of simultaneous signatures to be one of the actual matching address tuples at every slot. It rejects a partial assignment when any slot has no compatible row. Thus the absence of an unbranched solution is an exhaustive finite statement for this grammar, not an unsuccessful heuristic.

All 12 unbranched tests (3 keys × 2 depths × 2 omitted sides) are unsatisfiable. A second checker generates direct patch contacts rather than using the producer's anchor-bucket address finder, and solves the same projected constraints with compatibility bitsets. It independently confirms all twelve impossibility results. [Independent unsatisfiability and weight-signature results](../evidence/three-key-address-recipes/independent-unbranched-check.json) preserve the exact scope.

A simpler visible obstruction for the narrower, weight-preserving, unbranched vertex-image class: key 6's depth-two fixed child-weight signatures occur on at most 7 slots and depth three at most 10. Key 11's maxima are 7 and 11. Thus no weight-preserving fixed signature alone can work for all twelve values of either key if all address digits are prescribed that way. This does **not** rule out the extended grammar with XOR and inferred last digit, hence the separate exact constraint result above. Nor does it rule out a single formula outside the particular grammar (multiple actions, other depths, richer Boolean expressions or other constructions).

## 5. Comparison, direct patches, and deliberately broken control

The producer searched the fixed grammar on the four guards $p(a)=j$ for each coordinate $a$, chose a complete four-way partition with minimum sum of its assigned expression costs in that search, and inferred one final digit in each branch. The cost simply favors constants, direct images and fewer fixed relabelings/XORs, not a proof of global symbolic minimality. The chosen axes are 1,3,3 for keys 6,10,11 respectively. [All branch attempts, node counts and costs](../evidence/three-key-address-recipes/synthesis-attempts.json) are saved.

| | Previous guarded cover | New permutation recipes |
|---|---:|---:|
| Distinct guarded records/branch formulas for keys 6,10,11 | 25 | 12 |
| Required active instances | 36 | 36 |
| Level-two selected witnesses | 26 | 6 |
| Level-three selected witnesses | 10 | 30 |
| Exact new selected pairs that match any old saved pair | — | 2 |

Thus the recipe trades more depth-three witnesses and nontrivial digit expressions for fewer branches; **not** a claim of smaller runtime or globally minimal proof. No new tables or new obligations were introduced. The cover on the other 45 keys of the previous 48-key study is unchanged.

Independent direct geometry materializes all twelve actual level-one, two and three patches, reconstructing placements recursively, and checks every selected address pair, inferred anchor, full frame equation and shared panel. It also checks every one of the 36 old assigned witnesses from the 25 records against the *same* target pose. No generator or synthesis code is imported into the verifier; previous independent direct geometry and pose utilities/model are shared. This validates both covers, separately from the finite algebraic branch proof.

**Broken branch control:** deliberately apply key 11's $p(3)=0$ recipe at slot 1, $p=(0,2,3,1)$, where $p(3)=1$. A legal inferred translation $(0,0,4,0)$ exists and the anchors agree, but the actual relative frame is $(2,3,-4,1)$ at zero translation rather than the required $(2,1,3,-4)$. Thus the frame equality, not anchor legality, fails. The independent materialized patch check rejects this wrong formula. The correct branch for slot 1 still supplies a witness. We do not claim each branch predicate is necessary (some formulas can work outside it); failure of a chosen recipe or a grammar search is not C1 survival.

The evidence distinguishes the exact **selector and finite branch proofs**, the independent direct geometric checks, and the finite restricted-grammar nonexistence result. No result is asserted for other frame variables, arbitrary address depths, or global tile existence/nonexistence. Cumulative exclusions unchanged: 167,846 conditional C1 failures and 1,822,810 unclassified tables.

## 6. Reproduce and next priority

Python 3.10+, standard library, from repo root:

```bash
python3 experiments/synthesize_three_key_recipes.py
python3 experiments/verify_three_key_recipes.py
```

- [All twelve explicit formulas](../evidence/three-key-address-recipes/recipes.json), [36 selected witnesses and old-pair matches](../evidence/three-key-address-recipes/selected-witnesses.json), [summary](../evidence/three-key-address-recipes/summary.json)
- [Synthesis attempts](../evidence/three-key-address-recipes/synthesis-attempts.json), [independent branch equations](../evidence/three-key-address-recipes/independent-equations.json), [independent finite grammar refutations](../evidence/three-key-address-recipes/independent-unbranched-check.json)
- [Independent direct-patch check/broken control](../evidence/three-key-address-recipes/independent-check.json), [logs](../evidence/three-key-address-recipes/verify.log), [digests](../evidence/three-key-address-recipes/digests.json)

**Next priority:** extract dependency footprints of the selected branches, especially which other frame variables do not occur anywhere in the addresses or target rotation. Some branches already omit both alternating-orbit children 6 and 11 (e.g. key 11, $p(3)=0$), and the target for that key uses neither. Then their contact identities, conditional on activation, do not depend on the alternating representative at all. Prove this type of support-independence for the entire compact certificate, accounting separately for guards that actually use a changed orbit and for changes to the active state set. This is a more useful way to prepare a second-variable generalization than increasing the address grammar or collecting further examples. It is a proposed proof-lifting task, not a claim of additional C1 exclusions.
