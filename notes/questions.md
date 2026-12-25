# Questions from the learning sessions

A curated technical Q&A, not a verbatim transcript.

## The Hat
- **What is the basic shape?** One unbroken 13-sided polygon comprising eight congruent kites; the interior lines are just a construction scaffold. Hat is a nickname, not a mathematical symbol.
- **Why triangular coordinates?** Basis vectors (1,0) and (1/2, √3/2) generate a lattice; a,b are integer coordinates. √3 comes from the height of a unit equilateral triangle. The lattice L compactly describes all grid points.
- **What does the norm mean?** The squared length of a basis-coordinate pair is a²+ab+b². For distance, subtract the pairs first. The shoelace determinant sum of the listed vertices is 32; multiplying its absolute value by √3/4 gives 8√3 square units. Reversing vertex order changes only the sign.
- **Does nonperiodic mean random?** No. Finite motifs may recur; no single nonzero translation maps every tile of the entire infinite tiling to itself. Hierarchical order can be fractal-like without being translationally periodic.
- **How are candidates discovered?** Experiment, intuition, or computation suggests outlines; then prove existence of tilings and rule out *all* periodic arrangements. Generating a beautiful patch alone proves neither. There is no universal known recipe for arbitrary aperiodic monotiles.
- **Why study them?** Understand order without periodicity, identify minimal geometric constraints, develop finite proof techniques; materials/design applications are possibilities, not established applications of the Hat.
- **What changed after 2023?** The Hat–Turtle family and Spectre show one-tile aperiodicity with different reflection conditions. Higher-dimensional generalizations and simpler planar examples are separate research directions.

## The Chair
- **Is the Hat a projection of the Chair?** No. They are different objects: the Hat is a triangular-grid polygon, and a chair is a corner-deleted cubic-grid polytope.
- **What are bits?** The unit-cell index u is an N-tuple of zeroes and ones, not a binary encoding of a different object. C3 consists of seven cubes; C4 consists of fifteen 4D cube cells.
- **What is the slice illustration?** Fix the fourth coordinate in one of its two cell slabs: w=0 gives a full eight-cell 3D block, w=1 gives a seven-cell chair. Two labelled slices encode one 4D object. A projection of a tesseract is different; an axis-parallel slice through its interior is a cube.
- **Why is the plain chair so regular?** Its bare outline can tile periodically. Markings or geometric keys and locks constrain permitted face contacts. Chair44's actual physical shape includes details not drawn in the simple polycube diagram.
- **Chair made of chairs?** A scaled-up chair decomposes into 2^N congruent smaller chairs, eight in 3D or sixteen in 4D. This is a rep-tile identity, not by itself a proof of aperiodicity.
- **What is the page-two table?** Position specifies a child's placement; frame specifies its rotation. The successful 3D orientation assignment is input; the equations convert it to exact integer cell placements and the program derives touching pairs. The table is not the whole matching rule.
- **Degrees of freedom?** The independent choice of coordinate permutation of suitable parity for each noncentral child. With the central child fixed, 3^7 possibilities in 3D and 12^15 in 4D. The geometric subdivision itself is fixed.
- **How can local rules force infinity?** A unique parent cluster must exist for every tile, without overlaps; after rescaling the parents must obey the same rule. Induction gives unique clusters at every level. Any translation symmetry would preserve those clusters and be divisible by every power of two in the lattice, so must vanish.
- **What are the numbers 2388 → 44 → 33 → 15 → 1?** Counts of bare contacting poses, permitted poses, one-shell enclosures, two-shell-extendable enclosures, and the unique compatible parent per surviving enclosure. It is not one universal arrangement or one allowed tile.
- **Did Python verify the whole theorem?** It reproduced the finite certificate for the published orientation assignment, with no search cutoffs. The mathematical implication from these checks to a unique hierarchy is the paper's argument; this is not a Lean proof or a reproduction of physical key geometry.
- **What fails in 4D?** For the tested canonical assignment, admissible contact sets grow rather than stabilize early; offsets appear. The exact failure witness is two otherwise legal local supertiles that cannot be put back on an integer lattice after halving. This disproves C1 for that assignment, not the existence of all 4D chairs or aperiodicity of every alternative.
- **Why not brute force?** 12^15 = 15,407,021,574,586,368 assignments. The next research opportunity is a proven necessary condition that prunes many simultaneously, rather than trying all.
- **What is canonical?** A simple parity-based default orientation choice. Both the 3D and 4D canonical choices fail the closure test, whereas the special certified 3D assignment passes. A failed certificate is not proof of periodicity.
