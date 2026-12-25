# A face-local obstruction to 4D coarsening closure
25 December 2026 — exploratory finite witness certificate, not a claim of literature novelty.

## Result
For the specified model (full orientation frames, homochiral children, fixed translated central child, integer-grid registration), one explicit sufficient condition for **failure of C1** excludes **108 × 12⁷ = 3,869,835,264 distinct assignments**. It is approximately 0.0000251% of all 12¹⁵ assignments; it demonstrates a pruning mechanism but is not yet a practical complete search. It includes the canonical candidate. No claim about all 4D chairs or the existence of physical monotiles follows.

## Trace the canonical obstruction
Use the original code conventions: 0 denotes the central child; children 1–15 are the outer bit vectors in lexicographic order (excluding 1111). Let t=(0,1,1,1) and J=−I₄, a proper rotation. Relative pose q=(J,T) means a parent with orientation J and integer translation T. The actual coordinates of a cell center are doubled in the implementation.

For every assignment (because coordinate permutations preserve the underlying unmarked chair), these supertile pairs are nonoverlapping and touch:
- q=(J,4t): exactly eight cross-parent child pairs touch: (1,8),(2,7),(3,6),(4,5) and their reverses. The contact translations in their relative poses are zero.
- q=(J,2t) and q=(J,t): exactly the pair (1,1) touches.
- Child 1 is the (0,0,0,0) outer child. If its frame fixes axis 0, it fixes t and commutes with J. Thus the single child relative pose in the latter two configurations equals the parent relative pose.

For the canonical frames, the eight contacts required at (J,4t) comprise only r and r⁻¹, where r=((1,0,2,3),(-1,1,1,1),0) in signed-permutation/translation notation. One of r or r⁻¹ occurs between level-3 paths (0,1,5) and (1,8,8) of a supertile, as checked by exact cell adjacency. Its inverse occurs with the contact order reversed. This witnesses both in the hierarchical language P₀ without using any of children 9–15.

Consequently:
1. (J,4t) ∈ Σ(P₀), so a closure would have to contain (J,2t).
2. With this contact in the language, (J,2t) ∈ Σ, so a closure would have to contain (J,t).
3. With (J,t) legal, (J,t) ∈ Σ, but t contains odd coordinates. It cannot be halved and remain in the lattice. C1 cannot hold.

An earlier offset in the real iteration also means failure, so the logical argument does not assume the iteration reaches the third step.

## Generalize to a counted family
For the eight outer children on face v₀=0, write hᵢ for their signed-permutation frame. Choose h₁ with coordinate permutation fixing axis 0 (three proper choices), then h₈ with the required parity (12 choices). Let R consist of the two zero-translation contacts with relative orientations r=h₁⁻¹Jh₈ and r⁻¹ (one if equal).

Enumerate the three remaining disjoint child pairs (2,7), (3,6), (4,5). Require hᵢ⁻¹Jhⱼ to belong to {r,r⁻¹}. The reverse contact then belongs as well. Also require the two length-three paths (0,1,5) and (1,8,8) to be adjacent with relative pose in R. The seed test depends only on the fixed central frame, h₁, h₅ and h₈. It involves no other variable outside the face. The cross-parent contacts above depend only on the face frames, not on the seven other frames. Unmarked occupied sets are independent of permutations within each child, as all coordinate permutations preserve C₄ before signed reflection.

Counting these finite conditions with exact integer operations gives three qualifying choices for (h₁,h₈), each with 36 completions of the remaining six face frames, or 108 distinct face assignments. Each of seven remaining children admits any of its twelve parity-compatible coordinate permutations, independently. The cylinder families are disjoint because face assignments differ. This establishes the stated count without enumerating billions of full assignments.

## Evidence and limits
- [Script](../experiments/face_obstruction.py): enumerates the small face condition, directly checks the seed and three geometric parent configurations for every one of the 108 counted face skeletons, then checks 30 deterministic random full completions against the upstream hierarchical language.
- [Output](../evidence/face-obstruction.log).
- The formal implication relies on the original C1 definition and the unmarked chair symmetry, not on random samples. Random completions are regression checks only.
- This is a **sufficient rejection condition** for the particular restricted family. It is not a characterization of every failure. Its literature novelty has not been established.
- Next: find other seed paths and offset configurations and extract analogous constraints; quantify distinct union coverage, then compare against the 3D positive certificate and published 4D search spaces.

Primary source: [Kamenetsky, arXiv:2610.00916](https://arxiv.org/abs/2610.00916), pinned [Monotile-RN code](https://github.com/dimkadimon/Monotile-RN/tree/b174f72a00bf542e06274ce81aa9041e99b3e23f). This is an analysis of the model and reproduction, not an assertion that the result is new to the literature.
