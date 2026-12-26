# Alternating-orbit footprints of the twelve address recipes

26 December 2026. **Result:** five complete branches and seven additional p-slots of the [twelve saved recipes](three-key-address-recipes.md) are algebraically independent of the alternating-orbit representative. The other fourteen p-slot recipes have exact conditional failures. Crucially, their targets still occur: all 144 prescribed contact instances occur in $L_2$ in the bounded domain. From the materialized patches one can select a *fixed alternating-support-free address pair for each of the 36 (key,p) targets*: 34 at depth two and two at depth three. This certifies these **local seed contacts**, not the entire compact seed set or any new C1 exclusion.

## 1. Exact hypotheses and separation of dependencies

Retain the original one-variable slice's identity outer-zero and central frames, fixed retained singleton $e_3=(0,1,3,2)$ and its half-turn counterpart, free singleton slots fixed at (5,1), fixed triple representative $(0,1,3,2)$, and adjacent weight-two representative $p=\pi_{0011}$ ranging over its same twelve even choices with its cyclic orbit induced. The only added variable is **the alternating representative** $A=\pi_{0101}$, ranging over the four permitted even permutations commuting with $\sigma^2$:

| Slot | A (zero-based row tuple) |
|---:|---|
| 0 | (0,1,2,3) |
| 1 | (1,0,3,2) |
| 2 | (2,3,0,1) |
| 3 | (3,2,1,0) |

The cyclic partner $1010$ is determined by conjugation. Thus the only varying child frames when p is fixed are child **6** (0101) and **11** (1010). Write $X$ for the unsigned alternating matrix. In this four-element Klein subgroup $X^{-1}=X$ and $X^2=I$; in the signed-row matrix convention their frames are $h_6=D_{0101}X$, $h_{11}=D_{1010}C_\sigma X C_\sigma^{-1}$, where $C_\sigma$ is the coordinate-pushforward matrix for the cyclic index permutation.

Bounded scope: $12\times4=48$ labelled parameter points, three existing local seed obligations at each point, 144 frozen recipe instances. No arbitrary new parent poses, C1 closure tests or full compact seed tests. The [manifest](../evidence/alternating-recipe-dependencies/manifest.json) pins the twelve branch formulas and parameter domains.

Three notions of independence must be distinguished.

1. **Prescribed address:** a recipe branch and its five/three explicit digits are functions of p only. They are independent of X by definition. The inferred final digit may depend on X.
2. **Anchor and relative frame:** if the known address is $\alpha$ and the other prefix is $\beta'$ (exchange sides for left inference), the inferred child translation is
   $$\tau_j(X)=H_{\beta'}(X)^{-1}\big(T_\alpha(X)-2T_{\beta'}(X)\big).$$
   Legal inference requires $\tau_j$ to lie in the fixed injective reference translation set. When it does, common-anchor equality follows exactly; the common anchor is $T_\alpha(X)$, which need not be independent of X. Separately check $H_R(X)=H_L(X)g_F$. The target $g_F=\pi_v^{-1}E_b\pi_{v\oplus e_a}$ is independent of X for these three keys, since neither vertex of any target is alternating. Its single negative row gives the genuine panel condition at equal anchors.
3. **Activation:** for terminal state $s=(0,1)$ the [twelve-state criterion](twelve-state-prerequisite.md) needs obligation $u$ only if $u\in R_F^2(s)$. Here $(0,1),(0,2)\in R_F(0,1)$ for every p,X, witnessed by outer vertices 0000 and 0010 with their fixed frames. Further $(0,3)\in R_F(0,2)$ via the fixed vertex 0001. Thus both target states (0,2) and (0,3) lie in $R_F^2(0,1)$ **uniformly**, no assumption on the alternating representative needed. The complete state set can change, but these three obligations remain active on every point. This is a direct path proof, separately checked against actual panel requirements.

### Structural support lemma (uniform proof)

If at a fixed p-slot the source recipe's full two addresses avoid children 6 and 11, every frame factor in both addresses is constant in X. The known-anchor and prefix pose are fixed, so the uniquely inferred child translation equals its valid baseline value. Its frame likewise is fixed, as the full baseline addresses avoid those children. Hence the relative frame and actual genuine panel contact remain exactly as in the saved proof for **all permitted X**. This is stronger than comparing four numeric examples; it follows from the formulas. The same argument applies to any other fixed full-address witness avoiding 6 and 11. It assumes the target frame is unchanged and the partition model is unchanged, as they are here. Merely avoiding an alternating frame in the *anchor* does not guarantee the angular relation.

For rows that use a changing child, the audit normalizes frame words (known signed matrices and $X$; using $X^2=I$) and vector sums, giving the exact expressions for the known anchor and inferred translation. If inference is invalid we do not construct an address. If it is valid, the rotation residual is $H_L^{-1}H_Rg_F^{-1}$, checked on that address. Exact four-value guards then establish any remaining identities. This is finite-domain algebra, not a free-variable identity outside this group.

## 2. Exact twelve-branch classification

In the table, each listed p-slot has four characters for the four alternating choices 0,1,2,3. **V** = valid prescribed recipe, **I** = invalid inferred child translation (first broken premise), **F** = legal inference and equal anchor, but wrong relative frame. All rows remain active. This notation does not classify C1.

| Key | Branch value | p slots | Status per p slot, A=0,1,2,3 | Valid / 12 |
|---:|---:|---|---|---:|
| 6 | 0 | 3,6,9 | VIII; VIII; VIII | 3 |
| 6 | 1 | 0,7,10 | VVVV; VVVV; VVVV | 12 |
| 6 | 2 | 1,4,11 | VFFF; VIFF; VFFF | 3 |
| 6 | 3 | 2,5,8 | VVVV; VVVV; VVVV | 12 |
| 10 | 0 | 5,7,11 | VVVV; VFVF; VFFI | 7 |
| 10 | 1 | 1,8,9 | VVVV; VVVV; VVVV | 12 |
| 10 | 2 | 2,3,10 | VFFF; VVVV; VVVV | 9 |
| 10 | 3 | 0,4,6 | VVVV; VVVV; VVVV | 12 |
| 11 | 0 | 5,7,11 | VVVV; VVVV; VVVV | 12 |
| 11 | 1 | 1,8,9 | VIFF; VVVV; VVVV | 9 |
| 11 | 2 | 2,3,10 | VIVI; VIVI; VIVI | 6 |
| 11 | 3 | 0,4,6 | VVVV; VVVV; VFFF | 9 |
| **Total** | | | **18 I and 20 F** | **106/144** |

Exactly five complete branches (6.1, 6.3, 10.1, 10.3, 11.0) and seven further individual p-slots are support-free. The 22 all-four-valid p-slots coincide exactly with the rows whose baseline full addresses avoid 6 and 11. The structural support lemma proves these 88 instances without a finite guess. The other fourteen p-slots depend on the alternating representative: ten only pass at original A=0, and four additionally pass at A=2 (the half-turn). These four are 10/p=7 and 11/p=2,3,10. All are exact finite guards for the **specific frozen recipes**.

The known-anchor expressions normalize to constants for 27 of 36 p-slots, and the inferred-translation expressions normalize to constants for exactly 22. Independent evaluations agree with these counts; the other 14 inferred translations genuinely vary. Prescribed digits remain fixed in all 36. This explains why the anchor can be constant while the inferred digit and relative-frame validity change. [All normalized expressions, support sets and exact guards](../evidence/alternating-recipe-dependencies/footprints.json) and [every evaluated case](../evidence/alternating-recipe-dependencies/cases.json) are available.

## 3. Explicit positive and broken premises

**Key 11, p(3)=0.** Its previous analytic branch selects left prefix $(4,e_{p(0)})$ and right address $(12,2,2)$; inference gives left final vertex $e_{p(2)}$. With singleton indices used consistently, these are outer adjacent, singleton, and triple frames only. No child 6 or 11 occurs for any of the three p-slots in the branch, and its target vertices 0110 and 1110 likewise avoid the alternating orbit. The anchor $(8,0,12,16)$ and the frame equality in the [branch proof](three-key-address-recipes.md#uniform-branch-argument-and-exact-limits) therefore hold for every allowed alternating value, not merely $A=I$. This proves all 12 instances in this branch independently of A; activation follows from the fixed paths above.

**First broken inference (key 6, p-slot 3, A-slot 1).** Known address $(3,11,14)$ and prefix $(7,4)$ give
$$\tau_j(X)=(1,3,4,-2)\,X\,(4,0,4,4)^\top,$$
where the signed tuple denotes its matrix action. At A=0 this is $(4,4,4,0)$, a valid outer translation. At A=1 it is $(0,4,4,-4)$, which is not a reference child; A=2 and 3 also have a negative coordinate. Thus this recipe is valid only for A=0 at this p-slot. Failure is already at address inference, not a failure of the contact's existence or of C1.

**Anchor succeeds but frame breaks (key 10, p-slot 7).** Known address $(1,4,3)$ has *constant* anchor $(4,0,8,8)$ even though the other prefix $(3,6)$ contains the variable alternating frame. The inferred translation is $X(4,0,0,0)^\top$, so each A gives a different legal singleton, with common anchor preserved. But the relative-frame equation holds only for A=0 and A=2: for A=1 the actual relative frame $(3,1,4,-2)$ differs from the required $(3,2,1,-4)$; for A=2 the inferred address changes and the required frame is realized. This is an exact example separating anchor equality, inferred address dependence and angular equality. Independent cell-patch verification checks both outcomes.

These symbolic residuals are proved from the exact word/vector formula and checked on the full four-element domain. We do not assume that the partial guards apply when p or another fixed representative changes.

## 4. Stronger local result: the contact persists even when the recipe fails

The independent direct-patch checker materializes each of the 48 declared parameter points at levels 1–3, but checks **only these three prescribed targets**. It validates every inferred digit and both geometric and frame conditions on the completed addresses. It confirms 106 valid, 18 invalid inferences, and 20 wrong relative frames. Importantly, **all 144 required contacts actually occur in $L_2$, including all 38 failed-recipe cases.** This is a complete finite fact on the bounded domain, not an estimate or assertion of all compact prerequisites.

For each fixed (key,p-slot) intersect the *actual address pairs* giving its target in the four materialized patches. From these intersections, choose a pair that avoids 6 and 11. Exact result:

- 34 of the 36 (key,p-slot) contact targets have a common fixed, alternating-support-free address pair at level two.
- The remaining two, key 11 at p-slots 1 and 6, have no common level-two address pair across all four A values, although each individual table has its target at level two. They have common alternating-support-free level-three pairs:
  - p-slot 1: $(1,8,9),(5,12,5)$;
  - p-slot 6: $(1,8,2),(5,12,3)$.

The [36 explicit common witnesses](../evidence/alternating-recipe-dependencies/common-support-free-witnesses.json) give the selected depth, addresses, actual baseline poses and panel, and both intersection counts. These pairs contain no alternating index and their required frame does not use that orbit. The structural support lemma proves their angular/anchor/panel identities independent of A for fixed p. This is stronger than the original recipe persistence: even where those recipes break, the **local contacts** all have witnesses independent of the alternating variable. The existence of a common L2 pair at the 34 points and absence at the remaining two are exact finite intersection results, not general statements about other slot choices. The common witness choice per p is not yet a uniform symbolic formula in p.

The independent verifier imports the previous independent patch and recipe-inference utilities, not the symbolic dependency analyzer or closure finder. It reconstructs the frames, materializes cells, checks actual panel pairs and residual evaluations, and extracts only occurrences of the three target poses from those materialized patches. All 144 active statuses, 36 support-free target witnesses and the changed-orbit controls are checked. [Direct patch results](../evidence/alternating-recipe-dependencies/direct-patch-results.json) record per-instance actual target availability and the original selected recipe's panel. No new candidate-wide search or replacement closure is performed.

## 5. Boundary of result and next direction

This proves local contact identities on the stated p-by-alternating domain. It does **not** prove that all other $K_F(0,1)$ obligations survive when the alternating representative varies, nor that $R_F^2(0,1)$ is fixed, nor that C1 passes or fails on any newly considered table. Each of the 38 original recipe failures has a well-defined first broken premise; the exact required contact remains present. The cumulative number of excluded tables remains 167,846 and the number unclassified remains 1,822,810. No new C1 exclusions are claimed.

**Next priority:** perform a dependency audit for the *entire* compact seed cover, not another address search across the family. For each p value, first establish the activation paths (which may change for other obligations) and identify all additional $R_F^2$ states when the alternating variable changes. Then test whether the required contacts admit support-free address witnesses avoiding 6 and 11, as just proved for the three hardest original targets. If every required obligation is covered on that finite second-variable fiber, the compact implication gives a genuine family exclusion; if an obligation fails, record its exact missing seed or dependence. This is now more promising than further polishing the twelve old recipes, because the target-level result already shows they are replaceable with alternating-independent witnesses.

## Reproduce

From repository root, Python 3.10+, standard library:
```bash
python3 experiments/alternating_recipe_dependencies.py
python3 experiments/verify_alternating_recipe_dependencies.py
```

Artifacts:
- [Manifest](../evidence/alternating-recipe-dependencies/manifest.json), [full 144 cases](../evidence/alternating-recipe-dependencies/cases.json), [36 footprint expressions](../evidence/alternating-recipe-dependencies/footprints.json), [branch summary](../evidence/alternating-recipe-dependencies/branch-summary.json).
- [Independent patch check](../evidence/alternating-recipe-dependencies/independent-check.json), [direct results](../evidence/alternating-recipe-dependencies/direct-patch-results.json), [common support-free witnesses](../evidence/alternating-recipe-dependencies/common-support-free-witnesses.json).
- [Audit log](../evidence/alternating-recipe-dependencies/audit.log), [verification log](../evidence/alternating-recipe-dependencies/verify.log), [digests](../evidence/alternating-recipe-dependencies/digests.json).
