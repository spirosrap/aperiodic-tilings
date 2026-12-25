# Precise C1 rejection implication and trace of table 134419

26 December 2026. This note only formalizes the existing finite obstruction and replays **one** saved table. No additional family enumeration or full scan is performed. Reference: [Kamenetsky, pinned paper source, sections Frame markings and the contact language / A finite certificate for unique hierarchy](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.tex).

## 1. Definitions and quantifiers

Work in dimension four with the same full-frame marked, lattice-registered, homochiral chair model as the [independent audit](independent-cyclic-audit.md). Let

- $U=\{0,1\}^4\setminus\{(1,1,1,1)\}$, and $C=\bigcup_{u\in U}(u+[0,1]^4)$.
- $R=B_4^+$ be the group of 192 determinant-positive signed permutations. A pose $a=(g,t)\in R\ltimes\mathbb Z^4$ is the map $x\mapsto gx+t$. The ordered relative pose is
  $$\rho(a,b)=(g_a^{-1}g_b,g_a^{-1}(t_b-t_a)).$$
  Inversions of poses are $(g,t)^{-1}=(g^{-1},-g^{-1}t)$.
- A *touch* means disjoint interiors and sharing at least one unit codimension-one panel; contact merely on a lower-dimensional edge does not impose a panel rule. Write $\Omega$ for the finite set of all touching relative poses of two marked unit chairs. Adjacent bounded lattice chairs have bounded integer translations; therefore Ω is finite.
- Fix **one** frame table, with no assumed cyclic equivariance. The level-one substitution of the reference parent $2C$ is a partition into child poses $a_i=(h_i,\tau_i)$, $i=0,\ldots,15$. Child 0 is the translated central chair $(I,\mathbf1)$; the other children have $(D_v\pi_v,4v)$, $v\in U$, with parity-compatible permutations. These populate 240 distinct unit cells. Every parent pose $p=(G,T)$ has child poses
  $$p a_j=(Gh_j,T+G\tau_j).$$

### Initial contact language

Define the one-supertiling set

$$
 L_1=\{\rho(a_i,a_j):0\le i,j<16,\ i\ne j,\ a_i C\text{ touches }a_j C\}.
$$

For a **touching unit pose** $p=(g,t)\in\Omega$, define its child-contact expansion

$$
 X(p)=\{\rho(a_i,(g,2t)a_j):0\le i,j<16,\ a_i C\text{ touches }(g,2t)a_j C\}
$$

with both ordered directions (include the inverse of every relative contact). Because the parent shapes are disjoint and touching, the child placements are disjoint in interiors. The inside-parent contacts in either parent are already in $L_1$. Define

$$
 L_{k+1}=L_1\cup\bigcup_{p\in L_k}X(p),\qquad
 P_0=\bigcup_{k\ge1}L_k.
$$

Equivalently, the iterative operator can be written in inflationary form $L\mapsto L\cup L_1\cup\bigcup_{p\in L}X(p)$, starting at $L_1$. The two sequences agree since the recurrence starting at $L_1$ is monotonically increasing: $L_1\subseteq L_2$ and $X$ is monotone under unions. It reaches a fixed point because $\Omega$ is finite. This is the paper's least-fixed-point hierarchical contact language, with our $L_k$ notation avoiding its reuse of $P_i$ for the next closure.

Every pair in $L_k$ is actually realized in a finite level-$k$ substitution patch: at the next level, subdividing a touching parent pair realizes its child contacts. Conversely a touching pair in the next level either comes from the same parent or from two parents sharing a panel. Their relative (scaled-down) parent contact belongs to the previous level. Thus this language is the union over finite substitution patches, independent of any global extendability claim. The proof below needs only this finite-patch language specified by the C1 mechanism, **not** a proof that each locally occurring contact extends to a complete infinite tiling. If a different definition discarded finite-patch contacts with no global extension, the proof would need to be revisited for that definition.

### C1

Let $\mathcal G$ consist of parent poses $p=(G,T)\in R\ltimes\mathbb Z^4$ for which $2C$ and $p(2C)$ are interior-disjoint and touch by a panel. Define the exact cross-child requirement set

$$
 D(p)=\{\rho(a_i,p a_j):0\le i,j<16,\ a_iC\text{ touches }p a_j C\},
$$

with both ordered directions. For $Q\subseteq\Omega$,

$$
 \Sigma(Q)=\{p\in\mathcal G:\ (\forall i,j\in\{0,\ldots,15\})\;
   (a_iC\text{ and }p a_jC\text{ have disjoint interiors})\;\land\; D(p)\subseteq Q\}.
$$

The redundant child-disjointness clause is included to match the paper's quantifier over all 16×16 child pairs. Equivalently, every touching cross-child pair must be allowed by Q, including its ordered reverse. Here Q is inverse-closed. If the larger ambient pose group includes improper signed permutations, the argument still holds: our proper parent witnesses are included in its universal quantifier. Define $2Q=\{(g,2t):(g,t)\in Q\}$. A parent is aligned when $T\in2\mathbb Z^4$, otherwise an offset.

Coarsening begins at $Q_0=P_0$ and iterates

$$
 Q_{k+1}=Q_k\cup\{(G,T/2):(G,T)\in\Sigma(Q_k),\ T\in2\mathbb Z^4\}.
$$

The paper's **full C1** asserts that this process encounters no offset at any step, reaches its least stable language $P^*$, and satisfies the exact equality $\Sigma(P^*)=2P^*$.

In particular C1 implies the following weaker, quantified necessary condition (NC):

$$
 \exists Q\subseteq\Omega:\quad P_0\subseteq Q,\quad Q^{-1}=Q,\quad
 \forall (G,T)\in\mathcal G,\;
 D(G,T)\subseteq Q\ \Longrightarrow\
 \big[T\in2\mathbb Z^4\ \land\ (G,T/2)\in Q\big].
$$

Take $Q=P^*$ to obtain NC. Inverse closure follows from ordered contacts and from exchanging parents; doubling, halving and inversion commute in this signed-permutation group. **NC is not itself the full equality C1**. Refuting NC refutes C1; merely satisfying NC is insufficient to certify C1.

## 2. Soundness of the restricted transitions (no symmetry of the table)

Let $B_0\subseteq P_0$, and let $H\subseteq R$ be any chosen set of proper parent rotations (not a quotient of the tile marking). For each recorded step $p_i=(G_i,T_i)\in\mathcal G$ with $G_i\in H$, require the *complete* true set $D(p_i)\subseteq B_{i-1}$. If $T_i$ is even, adjoin $q_i=(G_i,T_i/2)$ and its inverse:

$$
 B_i=B_{i-1}\cup\{q_i,q_i^{-1}\}.
$$

**Lemma.** If any finite such chain ends in an admitted parent with at least one odd translation coordinate, then NC, hence C1, is impossible for that frame table.

**Proof.** Assume for contradiction there exists Q satisfying NC. For every i until the odd step, induct on i. Base: $B_0\subseteq P_0\subseteq Q$. Inductive step: if $B_{i-1}\subseteq Q$, then $D(p_i)\subseteq B_{i-1}\subseteq Q$ and $p_i\in\Sigma(Q)$. By NC, its translation is even and its halved pose is in Q. Since Q is inverse-closed, $B_i\subseteq Q$. At the last step the same implication requires an actually odd translation to be even, a contradiction. QED.

Membership of $G_i$ in a restricted H just selects witnesses from the full universal quantifier. The proof never assumes $\pi_{\sigma v}=\sigma\pi_v\sigma^{-1}$, invariance of P0, or cyclic invariance of a tiling. It applies without modification to the strict relaxed frame tables. The diagonal generator uses the eight proper diagonal signed matrices; the larger signed-cyclic generator uses 32 proper matrices, of which those eight are a subset.

### Inversion's three-step chain

In four dimensions $J=-I$ is a proper rotation. Let $t_j$ have coordinate j zero and all other coordinates one. For all allowed frame tables and any axis j:

1. At parent pose $(J,4t_j)$, the shapes share the face at coordinate j=0 and do not overlap. Exactly eight pairs of outer children touch: they have $v_j=w_j=0$, with w the bit-complement of v in the other coordinates. Their marked requirements are computed from the actual assigned frames. If every requirement is in a known subset of P0, NC forces $(J,2t_j)$ into Q.
2. At $(J,2t_k)$, exactly the two children at the all-zero **outer** index touch. That child's frame h is an unsigned coordinate permutation and its translation is zero. Choose k such that $h^{-1}t_k=t_j$. The one ordered child-contact type is precisely $(J,2t_j)$ (and its inverse, identical here). Thus Q must contain $(J,t_k)$.
3. Choose ℓ such that $h^{-1}t_\ell=t_k$. At $(J,t_\ell)$, only those two outer-zero children touch and their contact is $(J,t_k)$. The parent translation $t_\ell$ is odd. Contradiction.

The geometry is independent of marking: the outer child boxes meet the face at j=0 in a full panel grid; at multiplier 4 all eight face blocks touch complementary blocks, while multipliers 2 and 1 overlap only the all-zero face block in positive panel measure. Coordinate permutations preserve the unmarked chair. Choosing k and ℓ from h works for any outer-zero frame permutation, not just identity or cyclic permutations. The independent checker also computes all required pairs by exact cells rather than taking these geometric facts on faith.

### Diagonal closure and candidate-driven discovery

For each admitted child relative pose $r=(g,u)$ and each chosen reference-child pair i,j, solve the equation $\rho(a_i,p a_j)=r$:

$$
 G=h_i g h_j^{-1},\qquad T=\tau_i+h_i u-G\tau_j.
$$

Every actually admissible touching parent has at least one touching cross-child pair, so one of these equations discovers it when that contact is admitted. But discovery is **not** admission: independently require a true nonoverlapping touching parent and every exact cross-child antecedent. Then the lemma above applies step for step. A least worklist closure over restricted proper diagonal rotations is finite; if desired it can be extended to any proper parent rotation. For the negative result no completeness claim about the restricted search is necessary.

## 3. Single saved table, exact coordinates and base contacts

Table 134419 in the full singleton-relaxation archive has SHA-256 identifier `ccc9745aea796f9965e62cd223f3b9645d48e72e101659c972873cf0e04a2785`, half-turn outer-zero branch, base index 6109, replacement slot 10. This is a strict noncyclic singleton-orbit defect. The full P0 has 110 relative poses. We need only 20 specific base contacts, and the new targeted trace finds **every one directly in a level-two finite patch of 256 unit chairs**. No assumption of global extendability and no use of the remaining 90 P0 contacts is needed for this witness; only the fact that the defined P0 contains these explicit finite contacts.

Notation: signed axes [a,b,c,d] mean $x\mapsto(\operatorname{sgn}(a)x_{|a|},\ldots)$, using 1-based axes. Coordinates written as t or T are ordinary point translations in unit lengths, not doubled centers. Cell coordinates are integer *lower corners*. A negative sign maps cell coordinate u to -u-1 before adding t. Child indices: 0 translated center; 1–15 the outer vertices in lexicographic order (0000 through 1110). A depth-two path (i,j) has pose $(h_i h_j,2\tau_i+h_i\tau_j)$.

The [original full trace](../evidence/full-singleton-relaxation/representative-witness.json) and [expanded replay](../evidence/formal-c1/trace-134419.json) contain the actual table and all contact pairs. The next tables make the implication independently inspectable.

### 3a. Frame assignments (permutations in upstream 0-based notation)

| Child key | Permutation π |
|---|---|
| central | (0,1,2,3) |
| 0000 | (2,3,0,1) |
| 0001 | (3,1,2,0) |
| 1000 | (3,2,0,1) |
| 0100 | (0,2,1,3) |
| 0010 | (2,3,1,0) |
| 0011 | (2,1,3,0) |
| 1001 | (1,3,2,0) |
| 1100 | (1,2,0,3) |
| 0110 | (0,2,3,1) |
| 0101 | (1,0,3,2) |
| 1010 | (3,2,1,0) |
| 0111 | (0,2,1,3) |
| 1011 | (0,1,3,2) |
| 1101 | (3,1,2,0) |
| 1110 | (1,0,2,3) |

### 3b. Twenty base contacts, each with an actual depth-two occurrence

All relative translations here are (0,0,0,0). The two absolute translations therefore coincide; the shared panel is witnessed by the two adjacent unit-cell lower corners in the last column. Absolute frames and translations can be recomputed using the depth-two path formula above. The machine trace stores every field.

| ID | Relative signed axes | Paths A → B | Absolute poses A → B | Adjacent unit cells A → B |
|---|---|---|---|---|
| b01 | (-4,3,1,2) | (1,10) → (5,7) | [3,-1,-2,4]; (0,4,4,0) → [1,4,-3,2]; (0,4,4,0) | (0,3,2,0) → (0,4,2,0) |
| b02 | (-3,1,4,2) | (1,12) → (3,8) | [-4,-3,-1,2]; (4,4,4,0) → [-2,-4,3,1]; (4,4,4,0) | (3,3,3,0) → (3,3,4,0) |
| b03 | (-3,4,2,1) | (2,2) → (10,5) | [-1,2,3,-4]; (4,0,0,8) → [3,4,2,-1]; (4,0,0,8) | (3,1,1,7) → (4,1,1,7) |
| b04 | (-2,4,1,3) | (1,14) → (5,8) | [3,-1,-4,-2]; (0,4,4,4) → [1,2,-3,-4]; (0,4,4,4) | (1,3,2,2) → (1,4,2,2) |
| b05 | (-1,4,3,2) | (1,15) → (2,12) | [-3,4,-2,-1]; (4,0,4,4) → [-3,2,-4,1]; (4,0,4,4) | (2,1,3,3) → (2,1,3,4) |
| b06 | (1,-4,3,2) | (1,8) → (9,8) | [-2,-4,1,-3]; (4,4,0,4) → [4,-2,1,-3]; (4,4,0,4) | (3,2,0,3) → (4,2,0,3) |
| b07 | (1,2,-4,3) | (1,5) → (2,9) | [2,4,1,-3]; (0,0,0,4) → [2,3,1,4]; (0,0,0,4) | (1,1,0,3) → (1,1,0,4) |
| b08 | (1,2,4,-3) | (1,12) → (9,12) | [-4,-3,-1,2]; (4,4,4,0) → [3,-4,-1,2]; (4,4,4,0) | (3,3,2,1) → (4,3,2,1) |
| b09 | (1,4,-3,2) | (1,12) → (5,15) | [-4,-3,-1,2]; (4,4,4,0) → [-2,3,-1,4]; (4,4,4,0) | (3,3,2,1) → (3,4,2,1) |
| b10 | (1,4,3,-2) | (1,14) → (3,14) | [3,-1,-4,-2]; (0,4,4,4) → [3,-1,2,-4]; (0,4,4,4) | (1,2,3,2) → (1,2,4,2) |
| b11 | (2,-4,1,3) | (4,3) → (12,9) | [-2,4,-1,-3]; (4,0,8,8) → [4,3,-2,-1]; (4,0,8,8) | (3,1,6,6) → (4,1,6,6) |
| b12 | (2,1,-3,4) | (6,6) → (8,13) | [-1,-2,-3,-4]; (4,8,4,8) → [-2,-1,3,-4]; (4,8,4,8) | (3,6,3,7) → (3,6,4,7) |
| b13 | (2,4,-1,3) | (1,15) → (9,14) | [-3,4,-2,-1]; (4,0,4,4) → [1,3,-4,-2]; (4,0,4,4) | (3,1,2,3) → (4,1,2,3) |
| b14 | (2,4,1,-3) | (1,7) → (9,6) | [-4,2,1,-3]; (4,0,0,4) → [3,4,2,-1]; (4,0,0,4) | (3,1,0,2) → (4,1,0,2) |
| b15 | (3,-2,1,4) | (3,10) → (4,13) | [3,-1,-4,-2]; (0,4,8,4) → [1,-3,-4,2]; (0,4,8,4) | (0,2,6,3) → (0,2,6,4) |
| b16 | (3,-1,4,2) | (1,3) → (9,2) | [-2,1,3,4]; (4,0,0,0) → [1,3,4,2]; (4,0,0,0) | (3,0,1,1) → (4,0,1,1) |
| b17 | (3,1,-4,2) | (1,8) → (2,14) | [-2,-4,1,-3]; (4,4,0,4) → [-1,-2,3,4]; (4,4,0,4) | (3,2,0,3) → (3,2,0,4) |
| b18 | (3,1,4,-2) | (6,8) → (8,14) | [-3,-1,-4,2]; (4,8,4,4) → [-4,-3,2,1]; (4,8,4,4) | (2,6,3,5) → (2,6,4,5) |
| b19 | (3,4,2,-1) | (5,7) → (1,10) | [1,4,-3,2]; (0,4,4,0) → [3,-1,-2,4]; (0,4,4,0) | (1,4,3,1) → (1,3,3,1) |
| b20 | (4,3,-1,2) | (5,5) → (7,2) | [1,-2,-3,4]; (0,8,4,0) → [4,-3,1,2]; (0,8,4,0) | (0,7,3,1) → (0,7,4,1) |

For example b01 uses path (1,10), absolute frame [3,-1,-2,4], translation (0,4,4,0), and path (5,7), frame [1,4,-3,2], same translation. Their relative rotation is [-4,3,1,2] and relative translation is zero. Cells (0,3,2,0) and (0,4,2,0) are panel adjacent. The direct cell replay checked the entire depth-two patch for disjointness, not just these two cells.

### 3c. Eight parent steps from the base contacts

Let qi be the halved pose produced by step i. All required antecedents below are ordered contact types (including inverses); a repeated child pair type is listed only once in the requirement column. The touching-child-pair column enumerates actual cross-parent panel-adjacent pairs, and the machine trace gives each absolute pose and an adjacent panel-cell witness. For each step both parent cell sets are disjoint; all other cross-parent child pairs are non-touching.

| Step | Parent (G,T) | All touching child pairs (i,j) | All required contact IDs | Forced pose |
|---:|---|---|---|---|
| 1 | [1,-2,3,-4]; (0,4,0,0) | (1,5), (3,7), (5,1), (7,3), (9,13), (11,15), (13,9), (15,11) | b01, b04, b06, b10, b11, b16, b18, b19 | q1 = [1,-2,3,-4]; (0,2,0,0) |
| 2 | [1,2,-3,-4]; (0,0,0,4) | (1,2), (2,1), (5,6), (6,5), (9,10), (10,9), (13,14), (14,13) | b02, b03, b11, b13, b18, b20 | q2 = [1,2,-3,-4]; (0,0,0,2) |
| 3 | [-1,2,-3,4]; (0,0,4,0) | (1,3), (2,4), (3,1), (4,2), (5,7), (6,8), (7,5), (8,6) | b04, b05, b07, b08, b12, b16 | q3 = [-1,2,-3,4]; (0,0,2,0) |
| 4 | [1,-2,-3,4]; (0,4,0,0) | (1,5), (2,6), (5,1), (6,2), (9,13), (10,14), (13,9), (14,10) | b04, b05, b09, b14, b16, b17 | q4 = [1,-2,-3,4]; (0,2,0,0) |
| 5 | [-1,-2,3,4]; (4,0,0,0) | (1,9), (2,10), (3,11), (4,12), (9,1), (10,2), (11,3), (12,4) | b06, b07, b08, b10, b15 | q5 = [-1,-2,3,4]; (2,0,0,0) |
| 6 | [-1,-2,3,4]; (0,2,0,0) | (1,1), (2,2), (3,3), (4,4) | q4, q1, q2 | q6 = [-1,-2,3,4]; (0,1,0,0) |
| 7 | [-1,2,-3,4]; (2,0,0,0) | (1,1), (2,2), (5,5), (6,6) | q5, q3, q1, q2 | q7 = [-1,2,-3,4]; (1,0,0,0) |
| 8 | [-1,-2,3,4]; (1,8,0,0) | (5,5), (6,6), (7,7), (8,8) | q6, q7 | **ODD; impossible** |

Steps 1–5 use only b01–b20. Steps 6–7 use only earlier forced contacts; their own translations are still even, so C1 forces q6 and q7. The final parent is G=[-1,-2,3,4], T=(1,8,0,0). Exactly four child pairs touch. Their two distinct required contacts are q6 and q7, both self-inverse. Every coordinate and rotation for that final contradiction is shown explicitly here:

| Pair | Absolute pose A | Absolute pose B = parent × child | Adjacent cells | Relative contact and source |
|---|---|---|---|---|
| (5,5) | [1,-3,2,4]; (0,4,0,0) | [-1,3,2,4]; (1,4,0,0) | (0,3,0,0) → (0,4,0,0) | [-1,2,-3,4]; (1,0,0,0) = q7 |
| (6,6) | [2,-1,4,-3]; (0,4,0,4) | [-2,1,4,-3]; (1,4,0,4) | (0,3,0,2) → (0,4,0,2) | [-1,-2,3,4]; (0,1,0,0) = q6 |
| (7,7) | [1,-3,-4,2]; (0,4,4,0) | [-1,3,-4,2]; (1,4,4,0) | (0,3,2,0) → (0,4,2,0) | [-1,2,-3,4]; (1,0,0,0) = q7 |
| (8,8) | [1,-3,-2,-4]; (0,4,4,4) | [-1,3,-2,-4]; (1,4,4,4) | (0,3,2,2) → (0,4,2,2) | [-1,2,-3,4]; (1,0,0,0) = q7 |

The halved translation (1/2,4,0,0) is not in Z⁴. Under NC the last parent must be aligned, so this is the contradiction. The final pose is locally admissible under the forced language; we do **not** prove it extends to a global tiling.

The complete targeted replay, including coordinates for every pair in every step and membership checks for all twenty finite-patch base contacts, is reproducible without running any family scan:

```bash
python3 experiments/trace_134419.py
```

[Raw log](../evidence/formal-c1/trace-134419.log) · [Machine-readable expanded trace](../evidence/formal-c1/trace-134419.json).

## 4. Missing or spurious transitions: the asymmetry of negative evidence

| Error / approximation | Negative conclusion (odd-offset witness) | Positive conclusion (no witness / claimed C1 pass) |
|---|---|---|
| Initial language missing some genuine base contacts | A checked witness from the smaller true subset is still sound. | May miss rejection; cannot certify full C1 from an incomplete P0. |
| True coarsening transitions omitted (e.g. restrict rotations, bound translations, stop early) | Sound if every used transition is genuine and every premise is proved. | Restricted fixed point or no witness is merely inconclusive. |
| Extra false base contacts | Can manufacture an invalid rejection, unless every actual witness premise is independently shown in the true P0 or derived legitimately. | Cannot certify full C1 from a contaminated language. |
| A spurious transition: omitted required child-contact pair, untested overlap, wrong rotation/translation, or nonexistent touching parent | Can falsely admit a parent or derive an invalid contact; may produce a false contradiction. Direct exact rechecking of the used witness must catch it. | Apparent equality or failure obtained from incorrect geometry is also untrustworthy. |
| An extra *prerequisite* (require a contact that is not actually present) | Suppresses true admissible parents but does not create a false rejection if all used transitions are otherwise genuine. | Can conceal an offset. |
| Exhaustive exact full operator and full P0, no offsets, stable language, and exact equality Σ(P*)=2P* | Does not reject. | C1 holds in the fixed finite model. It is **not** yet a C2/C3 pass or an aperiodic tiling result. |

Thus a finite negative certificate has a smaller verification burden than a positive C1 certificate: all used facts must be **correct**, but no exhaustive enumeration of unused facts is required. In the preceding finite family exclusions, exhaustiveness is in the enumeration of *tables*, with at least one valid negative witness per table, rather than claiming the restricted operator equals the full one. A complete positive C1 claim additionally needs the full allowed parent rotation/translation candidate set, no missing or spurious contact sets, no artificial cutoffs, and exact language equality. A pass of the weaker NC inclusion alone is not sufficient for the paper's C1.

## 5. Assumptions and boundaries

- The model uses the given substitution, marked frames (H trivial), integer lattice registration, proper relative rotations and full-panel contact semantics. Different markings, substitutions, orientation groups or lattice rules are separate problems.
- The elementary soundness lemma is independent of the code and of cyclic equivariance. The actual checked certificate assumes the convention for the frame action and composition, exact integer geometry, and that the input table and recorded witness are faithfully loaded. The independent direct-cell verifier and explicit finite-patch base witnesses reduce these risks. These are computationally replayed checks, not a formally verified Lean kernel proof of the code or exhaustive enumeration.
- The paper's C1 quantifier ranges over all *locally pairwise-admissible* supertile poses. It is not restricted to contacts proven extendable in a complete global tiling. Replacing that quantifier with a weaker global-extendability condition changes the certificate problem; an odd local parent witness might not refute that different condition.
- The finite patch definition of P0 is the part actually required. For this table all necessary base contacts occur in a concrete level-two patch; the result does not depend on claiming every finite-patch contact extends globally. Global tiling existence, compactness, and a physical geometric implementation of the markings are separate matters.
- We do not assume C1 is necessary for *all possible* aperiodicity proofs or for every 4D monotile. C1+C2+C3 provides the paper's specific hierarchical mechanism; failure of C1 means that mechanism fails for the table. It does not show that the chair cannot tile, that every tiling with the table is periodic, that a different set of matching rules cannot work, or that no 4D shape can be a monotile.

**Scope:** the one-table witness implies C1 failure for table 134419. The preceding exhaustive family results derive their counts by matching every table to a valid such witness. This note does not expand that family, rerun its enumeration, or claim global tile nonexistence.
