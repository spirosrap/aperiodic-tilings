# Four-contact obstruction: two-round guarded prerequisite proof on a 384-table fiber

26 December 2026. **Result:** for the precisely defined fiber below, every table forces the four terminal contacts (three distinct in the identity outer-zero branch, four in the half-turn branch) under the necessary C1 closure implication. A common schedule of **12 + 7 aligned parent configurations** suffices, starting from actual level-three substitution contacts. The finite guard identity is exhaustively checked and separately replayed; it is not an unrestricted analytic characterization or a claim about the eight-block survivor pattern outside the tested blocks.

## 1. Clause, geometry, and quantifiers (general in the registered model)

Use standard basis $e_0,e_1,e_2,e_3$ of $\mathbb Z^4$, unit chair $C=\bigcup_{v\in\{0,1\}^4\setminus\{1111\}}(v+[0,1]^4)$, full-frame markings, proper signed-permutation rotations, and integer translations. The 16 reference child poses $a_i=(h_i,\tau_i)$ of $2C$ are the fixed translated central child $(I,\mathbf1)$ and 15 outer children $(D_v\pi_v,4v)$, with parity-compatible permutations. Child index 0 is central; 1–15 are lexicographically ordered outer vertices. Every unsigned coordinate permutation preserves the unmarked chair, so each allowed frame table gives the same underlying child occupancy partition.

A contact means interior-disjoint shapes sharing at least one unit codimension-one panel. Closed cubes may meet on their boundaries; lower-dimensional faces alone do not constitute a panel contact. A parent pose $p=(G,T)$ is genuine if $2C$ and $p(2C)$ are interior-disjoint and share such a panel. For every genuine parent pose let

$$D_F(p)=\{\rho(a_i,p a_k): a_i C\text{ and }p a_k C\text{ panel-touch}\}^{\pm},$$

where $F$ denotes the frame table, $\rho((h,t),(h',t'))=(h^{-1}h',h^{-1}(t'-t))$, and $\pm$ includes inverse poses. Let $L_m(F)$ be the contacts in the level-$m$ substitution patch and $P_0(F)=\bigcup_m L_m(F)$. The [quantified C1 proof](c1-rejection-implication.md) establishes the necessary condition

$$\exists Q:\ P_0(F)\subseteq Q\subseteq\Omega,\ Q=Q^{-1},\quad
\forall p=(G,T)\text{ genuine},\ D_F(p)\subseteq Q\Longrightarrow [T\in2\mathbb Z^4\land(G,T/2)\in Q].$$

This is weaker than exact C1, which requires the stable equality $\Sigma(P^*)=2P^*$. We may use just a finite subset of genuine parent configurations for a negative proof.

Take $G=\operatorname{diag}(-1,-1,1,1)$ and $T=e_j$, $j=0,1$. The reference parent occupies the lower unit cubes $\{0,1,2,3\}^4\setminus\{2,3\}^4$. For $T=e_0$ the transformed first two cell lower coordinates are $(-u_0,-u_1-1)$, because reflection of $[u,u+1]$ has lower endpoint $-u-1$. The second coordinate of the transformed parent is negative, so interiors are disjoint. A shared unit panel must be between reference cells $(0,0,x_2,x_3)$ and transformed cells $(0,-1,x_2,x_3)$, $0\le x_2,x_3\le3$. Both preimages have zero first two coordinates. For $T=e_1$, exchange the two coordinates. These are exactly 16 unit panels, divided among the four same-index child pairs $i=1,2,3,4$ (outer 0000, 0001, 0010, 0011); the central child has no cells on this boundary. This reasoning is independent of the frame table.

The corresponding $\tau_i$ are fixed by $G$, so for all allowed $F$,

$$q_{F,i}^{(j)}=\rho(a_i,(G,e_j)a_i)=(h_i^{-1}Gh_i,h_i^{-1}e_j),\quad i=1,2,3,4.$$

They are self-inverse: $G^2=I$ and $Ge_j=-e_j$. Consequently $D_F(G,e_j)=\{q_{F,i}^{(j)}:1\le i\le4\}$, deduplicated. Since $e_j/2\notin\mathbb Z^4$, **every** language $Q$ satisfying the necessary condition above must obey

$$\forall j\in\{0,1\}:\quad \neg\bigwedge_{i=1}^4[q_{F,i}^{(j)}\in Q].$$

This clause holds for every table of the stated registered/dissected model. It alone does not establish that any of its premises is forced for other tables.

## 2. Predeclared nontrivial fiber

In the larger independent-opposite-singleton family, fix the cyclic representative permutations at $e_3=0001$ and 0011 to $(0,1,3,2)$ and $(0,3,1,2)$ respectively (zero-based tuple notation). Retain cyclic conjugacy on nonsingleton orbits and the half-turn relation between $e_3,e_1$. Use both outer-zero branches $b\in\{0,1\}$ ($I$ or $\sigma^2$). Let the two independently free singleton frames at $e_0, e_2$ be indexed by lexicographically ordered odd permutations:

- $i\in\{5,10\}$: $(1,3,0,2)$ or $(3,1,2,0)$;
- $j\in\{1,6\}$: $(0,2,1,3)$ or $(2,0,3,1)$.

For each of these eight strata $s=(b,i,j)$, leave **all** four allowed alternating-orbit representative permutations $a=\pi_{0101}$ and **all** twelve odd triple-orbit representative permutations $t=\pi_{0111}$ free. Their Cartesian product $\Theta=D_{\rm alt}\times T_{12}$ has 48 parameter points; explicitly $D_{\rm alt}=\{(0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0)\}$ and $T_{12}$ is the complete set of odd permutations. The fiber is exactly $2\cdot2\cdot2\cdot4\cdot12=384$ distinct labelled frame tables. The retained representative values and choices are recoverable from the table, so this count has no geometric-equivalence assumption. Prior hard blocks 96/104/108/116 cover only four of the 48 $(a,t)$ values. The other choices are genuinely free within the stated fiber.

The terminal selector is $T=e_0$ for singleton slot $j=1$ and $T=e_1$ for slot $j=6$; here the slot $j$ differs from the coordinate index in Section 1. The 19 allowable aligned parent poses are exactly the union of even steps in the 32 saved diagonal chains, frozen before the guarded proof. No new parent pose discovery, inversion test, signed-cyclic closure, or full-family scan is used.

## 3. Guarded proof of the prerequisites

The conclusion below is a finite exhaustive guard proof, not a sample estimate or a free symbolic-variable identity over all permutations. The symbolic variables have the declared finite domains.

For a fixed stratum $s$ and contact $q$, define the initial guard

$$S_q=\{\theta\in\Theta:q\in L_3(F(s,\theta))\}.$$

For each aligned pose $p$ in the fixed pool, partition $\Theta$ by the complete actual dependency set $R=D_{F(s,\theta)}(p)$. Define $V_{p,R}=\{\theta:D_{F(s,\theta)}(p)=R\}$. Given support guards $H_q$ already proved admitted, the guard forcing the consequent of an even parent $p=(G,T)$ is

$$M_p(H)=\bigcup_R\left(V_{p,R}\cap\bigcap_{q\in R}H_q\right).$$

The new contact $q_p=(G,T/2)$ and its inverse gain the guard $M_p(H)$. For each $\theta$, conditional on a necessary language $Q$ existing for its table, induction on simultaneous rounds shows $\theta\in H_q\implies q\in Q$. This follows from actual seed contacts and the universal parent implication. Therefore this computation is a proof by finite cases on the parameter domain, not an invocation of a per-table C1 solver. Dependence of $R$ on the frame variables is preserved throughout; no spurious unconditional contact or equivariance assumption enters.

The certificate represents guards by 48-bit exact bitsets, with bit $12a_{\rm slot}+t_{\rm slot}$ denoting a parameter point in lexicographic domain order. Union/intersection are Boolean OR/AND. The verifier establishes all guard identities by independently constructing child frames, finite-level contact language, and complete geometric cross-child requirements, checking each of the 48 values in each stratum. This is a finite, independently checked proof of universal guard coverage on the fiber.

**Stronger than per-case chains:** the same two-round list of 19 aligned parent poses suffices in every stratum. For each of these poses the admission guard at its designated round is the full $\Theta$ (mask `ffffffffffff`), although the seed and prerequisite contact sets differ across tables.

| Round | Parent signed row axes | Translations $T$ (each a separate pose) |
|---|---|---|
| 1 (from $L_3$) | (-1,-2,3,4) | 4e₀, 4e₁ |
| 1 | (-1,2,-3,4) | 4e₀, 4e₂ |
| 1 | (-1,2,3,-4) | 4e₀, 4e₃ |
| 1 | (1,-2,-3,4) | 4e₁, 4e₂ |
| 1 | (1,-2,3,-4) | 4e₁, 4e₃ |
| 1 | (1,2,-3,-4) | 4e₂, 4e₃ |
| 2 (after all round 1 consequences) | (-1,-2,3,4) | 2e₀, 2e₁ |
| 2 | (-1,2,-3,4) | 2e₀ |
| 2 | (-1,2,3,-4) | 2e₀, 2e₃ |
| 2 | (1,2,-3,-4) | 2e₂, 2e₃ |

All signs indicate actual proper rotations, all translations even. The first round forces these 12 halved poses in $Q$; the second forces the seven listed unit-translation poses. For identity branch, the selected odd parent needs three distinct contacts (four touching child pairs); half-turn needs four. All are among the seven second-round consequents. Therefore **for every $F$ in the fiber, assuming the even coarsening implication and seed inclusion, the four contacts of the selected odd parent must be admitted.** The odd clause then contradicts necessary C1 for all 384 tables. This is a uniform finite schedule with a guarded finite-domain proof of its prerequisites.

The naive stronger requirement of using only the intersection of all seed contact sets in each stratum does not work with this pool: its 70–80 common level-three contacts enable zero of the 19 aligned configurations using the union of all guard-dependent antecedents. That is a limitation of the unguarded approach, not a counterexample to the necessary-contact conclusion. In fact none of the terminal requirements belong directly to $L_3$ at any parameter point in this fiber; the two rounds are the actual mechanism. We do not claim the schedule is minimal.

## 4. Independent checks and scope

A separate verifier imports **no project checker/finder module**. It independently enumerates the retained orbit frames (cyclic conjugation written with modular indices), reconstructs signed child poses, computes occupancy and complete ordered contacts by lower-cell endpoints, expands the level-one language twice by direct parent geometry, reconstructs every guard and checks the two uniform round identities. It builds the explicit 4,096-chair level-three patch for two small controls (104 and 114 distinct contacts) and matches the entire seed sets. Both scripts share the mathematical model and finite patch/coarsening implication, not implementations of frame/pose/geometry/guard arithmetic.

Independent closed-interval controls directly transform cube endpoints and count intersections by dimension, rather than using the generator's cell halo:
- $T=e_0,e_1$: 0 volumetric overlaps, 16 shared unit panels, exactly owner pairs (1,1)–(4,4); 284 lower-dimensional cell-pair intersections are ignored.
- $T=0$: 0 volumetric overlaps, 0 shared panels, 100 lower-dimensional intersections; not a panel contact.
- $T=e_0+e_1$: 16 volumetric overlaps (and some face contacts); rejected as overlapping, regardless of boundary contacts.
- For every fiber point and its selected terminal, the directly reconstructed prerequisite set equals the explicit formula in Section 1; all poses are involutions. Exact rational halving confirms denominator 2 for both odd offsets.

The producer checked 384 parameter points with union guards and fixed configurations, 2.573 s; the independent certificate checker checked all 384, 3.192 s. No 192-rotation full test or family-wide closure was needed. No cutoff, no inconclusive parameter point. Counts: 96 cyclic and 96 strict controls already excluded by exhaustive previous studies; 192 off-half-turn, of which 16 were previously tested in the four-hard-base pilot. The other **176** are new conditional C1 exclusions. Thus across the overall 1,990,656-table family there are now 167,648 distinct excluded and 1,823,008 untested. No C1 pass. These are counts of exact negative certificates, not proof of physical tile nonexistence.

## 5. Reproduce and decision point

From repository root, Python 3.10+, standard library only:

```bash
python3 experiments/four_contact_guard_fiber.py prepare
python3 experiments/four_contact_guard_fiber.py prove
python3 experiments/verify_four_contact_guard_fiber.py
```

- [Frozen manifest](../evidence/four-contact-guard-fiber/manifest.json) (all 48 parameter points, eight strata, 19 configurations)
- [Guard certificate](../evidence/four-contact-guard-fiber/guard-proof.json) (all seed supports, partitioned prerequisite guards, uniform rounds, terminal masks and table IDs)
- [Exact counts](../evidence/four-contact-guard-fiber/summary.json), [producer log](../evidence/four-contact-guard-fiber/prove.log)
- [Independent check and boundary controls](../evidence/four-contact-guard-fiber/independent-check.json), [verifier log](../evidence/four-contact-guard-fiber/verify.log)
- [Artifact and code SHA-256](../evidence/four-contact-guard-fiber/digests.json)

**Next decision:** the two-round schedule is proved for the full free alternating/triple-orbit domain under the specified fixed singleton and adjacent-weight-two representatives. Before broadening a search, derive the local guard identities for the twelve first-round contacts in terms of the fixed representatives, or transport this certificate under an explicitly proved coordinate conjugation preserving the allowed family and deduplicate orbits. A narrowly bounded follow-up could relax just one fixed representative and check the same schedule; if a guard fails, extract the first missing required contact with exact parameter assignment rather than declaring a C1 survivor. Distinguish this from a full C1 test. No claim that the same four singleton choices are the only inversion survivors of this fiber or of any broader family. The result is a conditional C1 obstruction, not C2/C3, a global tiling or global nonexistence theorem.
