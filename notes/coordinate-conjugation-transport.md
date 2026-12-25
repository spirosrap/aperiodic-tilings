# Coordinate-conjugation transport of the guarded four-contact proof

26 December 2026. **Result:** the entire 384-table [proved guard fiber](four-contact-guard-fiber.md) transports to a second, disjoint 384-table fiber in the same larger family. Of the reflected fiber, 188 tables are new conditional C1 exclusions. No wider candidate search or closure computation was run.

## 1. Why this route first

The coordinate conjugation route is more immediately promising than attempting to derive every first-round seed guard algebraically: it transports the whole already verified certificate using an exact symmetry theorem, including the two-round prerequisite proof, rather than testing new contact languages for each transformed instance. Its limitations matter: only conjugations that respect the stipulated family count toward that family, and transport does not prove that the source proof works for arbitrary fixed representative choices. Once the symmetry orbit is exhausted, algebraic prerequisite identities become the more valuable next direction.

## 2. Transport lemma (proof, not sampling)

Use the registered, full-frame marked chair model of the [formal C1 note](c1-rejection-implication.md). For a coordinate permutation $g\in S_4$, let $P_g e_i=e_{g(i)}$ be its unsigned permutation matrix in zero-based coordinates. Thus $P_g C=C$, $P_g\mathbb Z^4=\mathbb Z^4$, $P_g(2\mathbb Z^4)=2\mathbb Z^4$, and $P_g\mathbf1=\mathbf1$. The transformed frame table is

$$F^g_w=P_g\pi_{P_g^{-1}w}P_g^{-1}\quad(w\in U),$$

with translated central frame still $I$. The unsigned matrix is an isometric **coordinate relabelling**, not an extra allowed tile motion. Even when $\det P_g=-1$, conjugation preserves determinant of all proper rotations and hence preserves the homochiral motion model. Since $D_{P_gv}=P_gD_vP_g^{-1}$ and $\tau_v=4v$, the child pose indexed by $P_gv$ in $F^g$ is exactly the image of the original child under

$$\Phi_g(h,t)=(P_ghP_g^{-1},P_gt).$$

This is a bijective affine-pose group automorphism: it preserves multiplication, inversion, and ordered relative poses. Occupancy, disjoint interiors, panel adjacency (not lower-dimensional contacts) and child identities under their relabelling are preserved by the isometry. Inductively it maps the entire level-$m$ finite substitution patch, so

$$L_m(F^g)=\Phi_g L_m(F),\qquad P_0(F^g)=\Phi_g P_0(F).$$

For every genuine parent pose $p$, transport gives equality of its complete ordered cross-child requirement sets:

$$D_{F^g}(\Phi_g p)=\Phi_g D_F(p).$$

The map is bijective on genuine parent poses and commutes with even doubling/halving of translations. Thus for any language $Q$ in the registered universe,

$$\Sigma_{F^g}(\Phi_g Q)=\Phi_g\Sigma_F(Q).$$

Both the weaker inverse-closed necessary C1 implication, and full C1 (including the stable equality to $2P^*$) are equivalent under transport. In particular, **every finite odd-offset proof transports**, because actual seeds, all true prerequisites, even consequents and terminal odd translation are preserved. No new closure search is needed to exclude the target. This result holds in the *registered model* for all unsigned coordinate permutations, but does not imply that all permutations preserve the *larger restricted frame family*.

## 3. Exact global coordinate stabilizer of the specified family

Recall the larger family: cyclic conjugacy with $\sigma=(0\ 1\ 2\ 3)$ on nonsingleton orbits, outer-zero frame $I$ or $s=\sigma^2=(0\ 2)(1\ 3)$, retained relation $\pi_{e_1}=s\pi_{e_3}s^{-1}$, independent $e_0,e_2$ odd frames, central frame fixed. We count labelled frame tables rather than quotienting isomorphic ones.

**Sufficiency.** The global stabilizer $H$ is the subgroup

$$H=\{1,\ r=(1\ 3),\ sr=(0\ 2),\ s=(0\ 2)(1\ 3)\},$$

where $r$ is reflection of the coordinate cycle (a transposition of indices, not a physical reflection rule). Every member commutes with $s$, normalizes $\langle\sigma\rangle$ (sends $\sigma$ to $\sigma$ or $\sigma^{-1}$), and preserves the two distinguished singleton pairs separately. Thus it preserves the two permissible outer-zero frames, all nonsingleton cyclic equations, the half-turn equation on the retained pair, the parity domains and freedom of the other pair. These are exactly the family constraints; outside this family the general geometric transport theorem still holds.

**Necessity for a global stabilizer acting on every table.** A coordinate permutation preserving all family members must send the possible outer-zero value $s$ to itself, since conjugation cannot send a nonidentity permutation to identity. Its centralizer consists of the eight permutations that preserve the unordered partition $\{\{0,2\},\{1,3\}\}$. This is the order-eight normalizer of the cyclic group: the rotations $\sigma^k$ and their products with $r$ all normalize it and commute with $s$. If such a permutation exchanges the two pairs, it sends the independently chosen outer singleton frames to the retained pair. A permitted off-half-turn table can violate the relation between the free pair; the transported table then violates the required relation between the retained pair. Thus it cannot preserve the whole family. The remaining four permutations form $H$.

The necessity argument is about the **global** stabilizer, not a statement that an individual exceptional table cannot be transported into the family by other coordinates. For example, special extra symmetries may satisfy both singleton relations. Our proof count uses only $H$. Independent small countercontrols use one legal half-turn outer-zero off-half-turn source: all 16 permutations outside the centralizer fail the outer-zero domain; the four pair-exchanging centralizer elements fail the retained relation. They are failures of family membership, not C1 survivors or failures of the geometric conjugation theorem.

## 4. Transport of the specific 384-table fiber

The source fiber fixes representatives

| Orbit representative | Source value | Reflection $r$ image |
|---|---|---|
| retained $e_3=0001$ | (0,1,3,2) | (3,1,2,0) |
| adjacent weight-two 0011 | (0,3,1,2) | (2,1,3,0) |
| free singleton $e_0$ | odd slots {5,10} | odd slots {3,11} |
| free singleton $e_2$ | odd slots {1,6} | odd slots {0,8} |

Zero-based permutation tuples and slots are used, as in the original proof. The outer-zero branch stays unchanged. The alternating and triple reps still vary over their complete four and twelve choice domains, respectively. This follows from the proved family bijection: conjugation by $r$ maps the orbit equations bijectively and each orbit variable transforms within its permitted domain. The two free singleton slots transform by the explicit map (5,1)→(11,0), (5,6)→(11,8), (10,1)→(3,0), (10,6)→(3,8). The second fiber is thus $2\cdot2\cdot2\cdot4\cdot12=384$ distinct tables, and is disjoint from the first because its fixed retained and adjacent representatives differ. Its fixed representatives are those seen in the earlier base 6109 pilot; we now cover the full allowed alternating/triple domain, not merely that base.

The element $s$ preserves the original fiber: it fixes the nonsingleton orbit assignments and the retained pair relation, exchanges the opposite free singleton slots with conjugation by $s$, mapping their two domains onto each other. Hence $1$ and $s$ produce the source fiber, while $r$ and $sr$ produce the reflected fiber. The orbit of the verified source under the global stabilizer has exactly **768 distinct tables** (two disjoint fibers), not $4\cdot384$. The reflected certificate uses the transported 19 even parent poses. Its terminal rotation is $\operatorname{diag}(-1,1,1,-1)$, rather than the original $\operatorname{diag}(-1,-1,1,1)$; the odd shift is $e_0$ or $e_3$. Changing the rotation while forgetting to relabel the translation is not valid.

## 5. Counts and independently checked controls

The original guarded proof excludes all 384 source tables. By the proved conjugacy equivalence the disjoint reflected 384 also fail C1. The pure coordinate/ID transport code uses the exact source guard manifest and records its hash, the source/target mapping, subgroup images and reflected frame tables. It does not search any contact language.

| Reflected fiber membership | Tables | Previously excluded | New exclusions |
|---|---:|---:|---:|
| Cyclic | 96 | 96 | 0 |
| Strict half-turn defect | 96 | 96 | 0 |
| Off-half-turn | 192 | 4 | 188 |
| **Total** | **384** | **196** | **188** |

The four earlier off-half-turn IDs are from the 6109 pilot. The reflected family has no overlaps with the 384 source IDs; the independent verifier also reconstructs the entire reflected fiber directly from its stated variables and matches all 384 canonical IDs. It checks the 20 outsider countercontrols separately.

**Positive geometric controls (four only):** for two reflected and two half-turn transformations, both outer-zero branches and terminal axis variants, independently reconstruct all child poses and initial finite $L_3$ contact sets; verify complete, actual cross-child dependency covariance for the 19 even parent poses and terminal, replay both aligned rounds and check terminal odd parity. One reflected control explicitly materializes the two 4,096-chair level-three patches and matches their full contact sets. The reflected examples end in $G'=\operatorname{diag}(-1,1,1,-1)$ with $T'=e_0$ and $T'=e_3$. The two half-turn examples map to the same canonical ID as their sources, a useful control on counting rather than multiplying by group order.

**Deliberate breaks:** the outsider controls described above test family constraints independently. For a reflected terminal with source $T=e_1$, transporting $G$ but keeping $T=e_1$ gives an edge-only contact (no qualifying panel), unlike the genuine image $T'=e_3$. Conjugating frames while leaving child indices unrelabeled also fails exact equality of the marked child-pose sets. These negative controls expose missing hypotheses (family membership and consistent pose relabelling); none is an inconclusive C1 candidate.

The independent code uses its own coordinate push/conjugation and direct target-domain constructor, importing only the separate previous guard verifier's geometry/pose utilities (not the transporter or a search finder). Both share the mathematical registered model and source proof. Full transport for the target fiber follows from the general lemma, not extrapolation from the four replay controls; only membership/deduplication uses bounded finite algebra over the 384 source/target IDs. No new 192-rotation or restricted C1 closure search was launched.

Cumulative counts in the 1,990,656-table family: **167,836 distinct exclusions**, consisting of 167,648 previous C1 certificates and 188 new conclusions by verified conjugation. **1,822,820 remain unclassified** by these results. The 188 new ones are not directly scanned tables; they are logically excluded by transport. No restricted-test survivor or exact C1 pass was produced or sought. No global tiling or nonexistence assertion follows.

## 6. Artifacts and reproducibility

From repository root, Python 3.10+, standard library:

```bash
python3 experiments/coordinate_conjugation_transport.py
python3 experiments/verify_coordinate_conjugation.py
```

- [Proof source](../evidence/four-contact-guard-fiber/guard-proof.json), [source proof note](four-contact-guard-fiber.md).
- [Four-way transport map](../evidence/coordinate-conjugation/transport-map.jsonl), [all 384 reflected tables/source IDs](../evidence/coordinate-conjugation/reflected-fiber.jsonl), [exact counts](../evidence/coordinate-conjugation/summary.json).
- [Outsider countercontrols](../evidence/coordinate-conjugation/outsider-controls.json), [independent geometric controls](../evidence/coordinate-conjugation/independent-check.json), [verification log](../evidence/coordinate-conjugation/verify.log), [transport log](../evidence/coordinate-conjugation/transport.log).
- [Digests](../evidence/coordinate-conjugation/digests.json) for code and artifacts.

## 7. Next decision point

The uniform global-stabilizer orbit of this guarded fiber is now exhausted. **Switch to the algebraic route**, rather than multiplying by arbitrary coordinates or running more unexplained samples. A promising compact formulation uses the twelve ordered axis states $(a,b)$, $a\ne b$, with double-sign rotation $G_{ab}$ flipping axes $a,b$ and parents at scales $4e_a,2e_a,e_a$. The odd parent $e_a$ and aligned parent $2e_a$ involve the same four children $v_a=v_b=0$; their relative frames relabel the ordered pair by the inverse child frame. At $4e_a$ the eight zero-translation prerequisites on the shared face (complementing outer bit $a$) are candidate seed guards. A two-step implication on this twelve-state graph could turn the 19-configuration schedule into a reusable sufficient criterion. Establish the exact state/guard formula and small controlled equivalence to the existing saved proof first; then, only if it passes, ask which fixed representative constraints can be removed. A failed seed guard identifies a concrete missing premise of this proposed proof, not a C1 survivor. This is a proposed next exercise, not an additional result for new tables.
