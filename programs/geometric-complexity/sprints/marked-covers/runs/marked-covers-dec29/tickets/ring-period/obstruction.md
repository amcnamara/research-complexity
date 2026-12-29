# A single slot changes binary cup squares

**Sharp result.** The positive even universal moduli for the same top tuples on preferred $1/15$ filled $S_5$ actions and the natural oriented rings through five sheets over $`\mathbb F_2,\mathbb F_3,\mathbb F_5`$ are exactly the multiples of **120 signed half-twists**. This holds whether or not one requires the degree-one identification by restriction to the common drilled exterior.

Indeed, [the upper bound](upper.md) gives the stronger comparison at $120$. By the [checked action bound](../check-period/review.md) at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`, a universal modulus must be divisible by $60$. The actual plat below rules out $60$ even for an abstract binary graded ring isomorphism. If a universal modulus were $60$ times an odd number, one could follow its single-slot change by a signed multiple of $120$ to obtain a change by $60$. The actions still match by the same top tuples and the component ring isomorphisms compose. This is impossible.

## A knot and an alternative filling diagram

Use the six-strand adjacent plat, with crossings read from the top, right strand over left for a positive index and first top port down. The word and the top labels at the first member of each cap, as one-line permutations of $1,\ldots,5$, are

```math
(-1,2,1,-3,4,3)^5,\qquad (a,y,z)=(21435,42513,15432).
```

This is the [torus block](../planted-orbit/source.md) at the same pin. The example needs only the literal diagram. At **letter 16** change the exponent of generator three from $-1$ to $59$, retaining the other letters. This replaces one negative crossing by 59 positive crossings. The two diagrams have $30$ and $88$ crossings. In both, the top strand names reaching the bottom in order are $`5,2,1,4,3,6`$. Starting at top one the travel visits $`1,4,3,6,5,2`$, alternating downward and upward, so both are knots. Their oriented writhes are $10$ and $-50$. The changed strands have opposite orientations.

Use the upper geometric tuple $`(a,a^{-1},y,y^{-1},z,z^{-1})`$. In both diagrams the three bottom products are identity. The preferred longitude has permutation $a$, so the filling relation holds. Transitivity follows already from the spanning tree below. The two covers are matched by the prescribed tuple. Their first Betti numbers in characteristics two, three and five are $`(2,1,0)`$ in both cases.

## Why a rank change proves a ring change

For any space here, the connecting map of $`0\to\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to0`$ in degree one is $`x\mapsto x^2`$. On a triangle lift a binary cocycle to zeros and ones. Its integer coboundary divided by two is the product of the values on the first and second successive edges. Thus a degree-one class squares to zero exactly when it lifts modulo four. Its square is detected by some degree-one pairing when nonzero, by oriented duality on the closed cover. The rank of this linear square map is intrinsic to the graded binary ring.

We compute only degree-one groups and their reduction map. A presentation complex suffices because degree one with these coefficients depends only on the fundamental group, also after passing to a given cover. We apply the connecting-map criterion on the **manifold**.

## The relation matrices

For a word record for each starting sheet the endpoint and the integral chain of edges traversed. Use edges from $i$ to $`g^{-1}(i)`$ for a generator $g$ so traversal of a product is left to right for the usual left permutations. Append paths by adding chains at their successive starting sheets. Reversing a path negates the chain at its new start. This computes lifted word chains without writing out large free words.

At a positive crossing with labels $u,v$ output $`v,v^{-1}uv`$ and append $v$ to the raw path of the underpassing physical strand. At a negative crossing output $`uvu^{-1},u`$ and append $`u^{-1}`$ to the underpassing strand. Follow the indicated travel, inverting upward paths. Write $L$ for the resulting raw word and $s$ for writhe. The relators in order are the three bottom pair products and $`a(a^{-s}L)^{15}`$, by [the preferred path calculation](../framed-period/period.md). This last relator is essential.

There are fifteen oriented generator edges. Write $`a_i`$ for the edge of $a$ starting at sheet $i$, and similarly for $y,z$. Set the cochain values on $`a_1,a_3,y_1,y_3`$ to zero. These connect $1$ to $2$, $3$ to $4$, $1$ to $4$ and $3$ to $5$, a tree. Subtracting a vertex coboundary gives a unique such representative over either coefficient ring and commutes with reduction. The remaining eleven columns are

```math
a_2,a_4,a_5,y_2,y_4,y_5,z_1,z_2,z_3,z_4,z_5 .
```

For each relator take starts $1$ through $5$ in order. The following are the two lifted relation matrices modulo four, one digit per coefficient. A cochain is closed if the matrix kills its column over the chosen coefficients.

```text
       old           new
 1   33001010013   11202111322
 2   01003030101   23202333232
 3   13300300311   31103203002
 4   30100101130   12301202003
 5   00300010000   00300010000
 6   11033000031   33232303122
 7   00130000000   00130000000
 8   02033003100   20232302231
 9   03010000013   21211101322
10   03011301300   21212002213
11   00010030000   00010030000
12   03311010303   21112111212
13   33111101033   33113303211
14   11330303301   11332101123
15   01133133100   23332032231
16   02000030102   00200131301
17   13320303003   11122202020
18   30200301230   32202002011
19   02222333301   22021131031
20   30002303030   12221222121
```

## Short certificate

The two binary kernels have the same basis in these top edge coordinates,

```math
u=(0,1,1,1,0,1,1,0,1,1,1),\qquad
v=(1,0,1,1,1,0,1,1,1,0,1).
```

Indeed both columns are killed modulo two, and rows $`1,2,3,4,5,6,9,10,16`$ on the first nine columns give an invertible minor modulo two in each matrix. For the old matrix the columns

```math
(0,1,3,3,0,1,3,2,3,1,3),\qquad
(1,0,3,3,1,0,3,1,1,0,3)
```

are killed modulo four and reduce to $u,v$. Every class lifts.

For the new matrix the sum of rows $`13,14,18,20`$ modulo four is

```math
(0,0,0,2,0,2,2,0,0,2,2).
```

This row is even and pairs to two modulo four with any lift of $u$. So $u$ cannot lift. The column $`(1,1,2,2,1,1,2,3,0,1,2)`$ lifts $u+v$ and is killed modulo four. The rank of the binary square has changed from **zero to one**. In particular there is no choice of identification of cohomology groups that preserves the ring.

## What restriction to the exterior would require

The common kernel in *top edge coordinates* in this example does not imply equal restrictions to the whole drilled cover. The slot circle has permutation $42513$, with two transpositions and a fixed point. Reading the square of the entering product from sheet one gives the chain $`(1,1,-1,0,-1,-1,0,0,1,0,1)`$ in tree coordinates, up to reversal of the circle. It evaluates to one modulo two on $u$. Thus on this length-two lift the old class annihilates the meridian but does not annihilate the new slope, which adds $`\pm15`$ times the lifted longitude.

More generally, for any simultaneous changes by multiples of $60$, binary degree-one restriction agrees exactly when every length-two circle lift with $d/2$ odd in [the notation of the upper proof](upper.md) vanishes in the old filled binary homology. Necessity follows by evaluation of the new relations. Sufficiency follows by inclusion of the old restriction subspace in the new one and equality of Betti numbers.

For a *particular* pair, restriction to a chosen exterior can fail even though an oriented natural comparison exists. Treat the slot and a consecutive idle slot as separate, changing the two exponents from $`(-1,0)`$ to $`(59,60)`$. On the exterior with both circles drilled the same class fails at the first new slope. Combining the adjacent slots gives a single change from $-1$ to $119$, so the upper proof using one circle gives the natural ring comparison. The universal minimum is the same with either requirement.

## Verification

[The Python replay](witness.py) derives the matrices over the integers before reduction. [The Lean replay](TwistTest.lean) separately propagates both literal walks with eleven coefficients modulo four packed in octal digits. Each addition is digitwise before masking because two residues sum to at most six. Subtracting from all fours gives digitwise negation after masking. Five such records each carry the endpoint in a twelfth digit. The two walk theorems check the bottom naming, writhe, longitude permutation, endpoints of every relator and both tables. The remaining theorems check both binary kernels, lifts on the old side, a surviving nonzero lift and all $2048$ attempted lifts of the obstructed vector on the new side. Each printed axiom list consists only of `propext`. These are kernel reductions in Lean 4.19.0. The topology, path interpretation, tree gauge, relation between lifting and squares, and universal comparison remain mathematical arguments.

From the repository root run

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/ring-period
python3 -B "$d/witness.py"
(cd lean && ~/.elan/bin/lean "../$d/TwistTest.lean")
```
