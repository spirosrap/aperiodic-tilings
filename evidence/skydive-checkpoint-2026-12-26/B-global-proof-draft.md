# From the 4D chair certificate to a global tiling

**Verdict.** The [specified table](candidate.json) gives a nonempty strongly aperiodic **marked, lattice-registered** tiling space. Every admitted tiling has unique nested partitions into complete marked supertiles. Its symmetry group has order dividing **16**, and [16 occurs](SYMMETRY.md). The implication below is mathematical. Its finite premises for this table are computer-assisted and [independently replayable](FINITE.md).

## Model and premises

Use the [pinned model](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L83-L97) and [Proposition 7.1](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L99-L117). Put $e=(1,1,1,1)$ and $C=[0,2]^4\setminus(1,2]^4$. A pose $(G,a)$ acts by $x\mapsto Gx+a$, with signed permutation $G$ and integer $a$. Full frames distinguish tiles. In $2C$ the central child is $(I,e)$ and the outer children are $(D_v\pi_v,4v)$ for binary $v\ne e$. The outer zero is $(I,0)$. All child frames are proper. The table gives zero-based rows, with signs applied on output.

Admission requires a whole-space tiling on this lattice satisfying the indexed panel and relative frame rule $F^*$ on every shared unit 3-panel. Lower-dimensional contacts carry no rule. Write $P_0$ for the substitution contact language, $P^*$ for its coarsening closure, and $\Sigma(P)$ for all disjoint parent placements touching the reference parent along fine panels with every cross-child contact in $P$. The argument uses three finite facts.

* **C1** gives $\Sigma(P^*)=2P^*$ with no offsets along the closure. Here $2p$ doubles just the translation.
* **C2** identifies the full facet rule with the ordered contact rule $P^*$. All 563 relative poses have proper frames.
* **C3** gives a unique compatible parent (U) for every live enclosure and the presence of all children (Pr) upon adding **any** compatible enclosure of that parent's center. If the reference tile is the center, all its siblings are already present.

## Existence

Every finite substitution patch is legal. Siblings give the seed contacts. Children in distinct parents sharing a panel come from parents sharing a coarse panel, since the parents are unions of cells of a common doubled grid. Their contacts are exactly those given by the cross-child operator $X$. Thus the least fixed point $P_0\subseteq P^*$ contains all contacts at every finite depth.

Take the fully subdivided level-$k$ chair with frame $I$ and anchor $b_k$. Set $b_0=0$ and
$$
 b_{k+1}=\begin{cases} b_k-2^k e&k\text{ even},\\ b_k&k\text{ odd}.\end{cases}
$$
The old patch is exactly the central or outer-zero subpatch, respectively, including marks. At $k=2m$ its support contains $b_{2m}+[0,4^m]^4$ with $b_{2m}=-(4^m-1)e/3$. These cubes exhaust space. The nested union covers, is locally finite by the lattice, and has disjoint interiors. Any contact already occurs at finite depth. This supplies arbitrarily large supertiles and hypothesis (1) of [Theorem 11.1](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L202-L210).

## From local parents to a partition

In any admitted tiling each open unit cell has exactly one owner. Let $E$ consist of the panel neighbors of $T$. This enclosure is live because the neighbors of $T\cup E$ supply a legal second shell. Apply U. **The proposed center is present before Pr is used.** In block $2v+[0,2]^4$ the center occupies the corner cell at $e+v$. Its four in-block face neighbors belong to the outer child $v$. Thus the center either equals $T$ or touches it. Each cell across a panel of $T$ is already occupied by $E$. Compatibility excludes any different overlapping placement, even one with the same support and a different frame.

The center's actual enclosure is therefore an eligible $E'$. Pr puts every child into the tiling, including siblings that do not touch $T$. Now this same complete parent is compatible at every one of its children. U there gives the identical marked parent. This proves a partition and excludes every competing grouping.

## The lattice phase and iteration

For adjoining parents $(G,a),(H,b)$, disjointness and all cross-panel tests give
$$
 (G^{-1}H,G^{-1}(b-a))\in\Sigma(P^*)=2P^*.
$$
Hence $a\equiv b\bmod 2$. The adjacency graph is connected by walking between unit cells, recording changes of owner. This works even before coarse alignment. **Subtract one common residue representative $r$ before halving.** The resulting poses $(G,(a-r)/2)$ are integral and tile. Each coarse contact lifts to fine panels and has relative pose in $P^*$. The literal $a/2$ at [line 115](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L115) can fail, as $b_1=-e$ illustrates.

Changing representatives gives a common integer translation, so uniqueness and equivariance give the same pulled-back grouping. Any proposed larger supertile has the same phase as its constituent parents, since its child offsets at this step are even. A rival level-$(k+1)$ partition would induce a level-$k$ partition and then a rival grouping at the quotient level. Each larger supertile is a union of complete smaller ones. Iterating in original coordinates gives one common level-$k$ anchor residue $r_k\bmod 2^k$, starting with $r_0=0$ and setting $r_{k+1}=r_k+2^k r$ for the phase $r$ at the next step. This proves hypothesis (3). Only $\Sigma(P^*)\subseteq 2P^*$ is needed for this descent.

## Symmetry

Registration is a **model assumption**. A marked symmetry $x\mapsto Rx+t$ sends $(G,a)$ to $(RG,Ra+t)$, hence $R\in B_4$ and $t$ is integral. Connectedness and proper relative frames force one handedness throughout, so $R\in B_4^+$. This verifies the linear-part requirement in hypothesis (2). Acting on complete supertiles preserves the substitution by left composition. Uniqueness therefore preserves each level's partition and marked anchors.

A period must preserve every level's anchor residue, hence lies in $\bigcap_k 2^k\mathbb Z^4=\{0\}$. The linear-part homomorphism consequently has trivial kernel. Its image has order at most $2^3 4!=192$, excluding every infinite-order symmetry, including screws. This proves [strong aperiodicity](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L51-L59) in the stated space.

In fact the finite group fixes the average of an orbit. Exactly $2^m$ closed unit cells contain that point, with $m$ its number of integral coordinates. A symmetry stabilizing such a cell fixes its marked owner, hence is the identity. The action on these cells is free. Thus the order divides $2^m$ and hence 16.

[Boundary tests](BOUNDARIES.md) show why a common ancestor and a fixed integer origin are unnecessary. A [legal three-tile patch](SYMMETRY.md) even fails to occur in **any** finite supertile. The [global enclosure census](ENCLOSURES.md) quantifies this distinction. [Unmarked geometry, enforcement of registration and physical realization](https://github.com/dimkadimon/Monotile-RN/blob/b174f72a00bf542e06274ce81aa9041e99b3e23f/paper/paper.typ#L192-L200) are outside this result.
