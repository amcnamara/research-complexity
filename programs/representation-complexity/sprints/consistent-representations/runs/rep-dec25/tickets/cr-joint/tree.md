# Testing a single choice of phases on a branching tree

**VALUE · cr-joint · 26 December 2026 UTC · witness.** The support of a nonnegative tree tensor network admits a polynomial-time test for replacing **each local entry** by its square root times a fixed complex phase. Success gives two real amplitudes on the supplied tree, with all edge dimensions at most twice the source dimensions. The test is necessary for this transformation to work uniformly over the positive entries. A matched pair has identical ordinary and nonnegative ranks on every cut but different answers, even allowing arbitrary local angles.

This result complements the [two-state train criterion](train.md). Here the tree and state counts are general. The local operations commute. In the train criterion a higher-dimensional register can use noncommuting operations in time order.

## Source and statement

Use a rooted binary tree with one observed finite-alphabet variable at each leaf. Each hidden edge has a finite state set. A local entry specifies the incident states and, at a leaf, the symbol. Every node has its own table. The root has a dummy parent edge of size one. Let $m$ count supported entries in all tables, keeping separate coordinates even for equal numerical values. Zero entries stay zero. For input $x$ let $`\mathcal L_x`$ consist of all supported edge labelings. Let $`a(p)`$ be the zero-one incidence vector of the entries used by $`p\in\mathcal L_x`$, one per node. Suppress $x$ in this notation.

For every positive assignment $w$ to the support seek local angles $`\pi u_j`$, chosen **once before** the weights. Define

```math
P(x)=\sum_{p\in\mathcal L_x}w(p),\quad
w(p)=\prod_{j:a_j(p)=1}w_j,\quad
f(x)=\sum_{p\in\mathcal L_x}\sqrt{w(p)}\,\exp(i\pi\, a(p)^\top u) . \qquad (1)
```

The amplitudes are the real and imaginary parts of $f$. Scalar contraction uses exactly the old tree. Splitting each intermediate complex entry into two real coordinates gives a single real vector. For a cut at edge $e$, each column indexed by the exterior and one output coordinate is a real linear combination of the real and imaginary parts of the $`r_e`$ interior functions. Thus the joint rank is at most $`2r_e`$ simultaneously on every edge. At singleton leaves the alphabet gives another upper bound. The output dimension is two even when many paths contribute on one input.

**Criterion.** Form rows $`d=a(p)-a(q)`$ only for pairs on the **same** word such that the edges labeled differently form a nonempty connected set, with adjacency by a common endpoint. Write $A$ for this conceptual matrix. Then $`|f(x)|^2=P(x)`$ for every input and every weight assignment on the support exactly when

```math
A u\equiv \tfrac12\mathbf 1\pmod 1 . \qquad (2)
```

There is a polynomial bit algorithm to decide (2) and return angles in units of $`\pi`$ as dyadic rationals of polynomial bit length, without listing the words or pairs. A shift of a coordinate by an integer can change a sign but preserves (2).

### Proof, including disconnected disagreements

For necessity keep only the entries from one such pair, by continuity in the weights, and set all retained weights to one. On the given word a supported labeling must choose the same alternative at both ends of every changed edge. Connectivity leaves exactly the two labelings. Their two unit complex numbers sum to a vector of squared norm two only when the phase difference is a right angle modulo $`\pi`$. This gives (2).

Conversely expand $`f\overline f`$. For any ordered pair of distinct labelings choose the component containing the first differing edge in a fixed ordering. Exchange the two sets of local choices at the incident vertices of this component. Its boundary edges agree and every changed edge incident to one of these vertices belongs to the component. This is a fixed-point-free involution, regardless of the number of other differences. Comparing the first labeling with the first switched labeling gives a row of (2), since they differ exactly on the chosen component. Hence for the two products $`a,b`$ of local complex entries on this component, $`a\overline b=-b\overline a`$. The exterior factors are unchanged. The two ordered cross terms cancel, leaving precisely the diagonal sum (1). Overlapping potential components on different pairs cause no consistency problem because (2) uses the same $u$ for all of them.

## Deciding the system from local supports

The following algorithm decides the continuous-angle question. Elementary row operations over the binary field alone would miss feasible inputs.

**Bound on precision.** Take $`m\ge1`$ and $`b=1+m\lceil\log_2(m+1)\rceil`$, and set $`M=2^b`$. The empty support is immediate. If (2) has a real solution, fix the resulting real right hand side $Au$ (half-integers). Choose independent rows spanning the row space and equally many columns giving a nonsingular square minor. Solve those rows with other variables zero. All rows remain satisfied over the reals since the right hand side came from a solution. Cramer's rule gives common denominator dividing twice the absolute determinant of that minor. The determinant is at most $`m^{m/2}`$ by the row norm bound. Multiplying the solution by the odd part of that determinant preserves (2) and leaves denominator dividing $M$. With no rows take zero. Thus it suffices to solve

```math
A y\equiv (M/2)\mathbf 1\pmod M,\qquad u=y/M . \qquad (3)
```

The size of $M$ as a number is immaterial to this algorithm. The number of bits is $`b+1`$. Trying smaller $b$ directly tests a particular power-of-two phase alphabet.

**Subtree information.** At each node track an ordered pair of parent-edge labels. Include the parent edge in the local test for connectivity, as a dangling edge. Keep the following three cases.

1. There is no difference.
2. There is a single connected component reaching the parent through unequal parent labels.
3. There is a single connected component strictly below an equal parent edge.

Any buried component cannot reconnect outside. Thus discard a partial pair with more than one component. At a leaf require equal observed symbols. At an internal node choose two allowed entries and match their child labels to the ordered child pairs. Their words concatenate freely because the child scopes are disjoint. If a child has a buried component there can be no other difference, including on the parent edge. Otherwise all differing child edges and the differing parent edge, if present, meet at this node. These rules compute the three cases. Request case 3 at the root.

In each state store generators for the module over $`\mathbb Z/M\mathbb Z`$ spanned by $`(d,1)`$ for all partial differences in that state, with coordinates outside the subtree zero. Use the local pair's difference and trailing one to start. For every independent combination of child generators and local row, add partial differences using the bilinear rule

```math
(s,c)\star(t,e)=(es+ct,ce) . \qquad (4)
```

On actual rows this adds the two differences and preserves the trailing one. Bilinearity shows by induction that combining generators spans exactly the module of all attainable rows, even though a stored generator need not be an attainable row. Pool alternatives for the same state by taking the span of their union. The root module annihilates $`(y,-M/2)`$ exactly in (3). Thus the implicit exponential list is never needed.

**Compression and solution.** In any matrix of augmented rows, pick a nonzero entry of smallest two-adic valuation, invert its odd factor modulo $M$ and scale its row by that unit. The pivot is a power of two dividing every other entry of the current matrix. Subtract multiples of its row to clear its column elsewhere. Keep the row and continue on the remaining rows. These operations preserve the generated module. Each new pivot uses a fresh column, leaving at most $`m+1`$ rows. At the final solve transform the last coordinate into the right hand side of (3) and choose pivots only in the coefficient columns. Reject a zero coefficient row with nonzero right hand side or a pivot row with right hand side indivisible by the pivot. Each test is necessary since the pivot divides every coefficient in that row. Otherwise choose free variables zero and back-substitute in reverse order, solving each single congruence since its right hand side remains divisible. Later choices cannot alter already satisfied lower rows because earlier pivot columns were cleared there. This gives a witness.

There are polynomially many ordered edge-label pairs, local entry pairs and, with two children, at most $`(m+1)^2`$ pairs of generators per combination of child cases. All arithmetic is on polynomially many bits, including the inversions of odd residues. This proves polynomial recognition and symbolic angle construction. [tree.py](tree.py) implements the three cases, the module calculation and substitution using integers.

## Composition and explicit edge costs

* **Products.** Join two passing trees on disjoint variables by a single supported root product. It multiplies their complex scalars. This uses the same two real outputs at every repetition. A connected difference cannot cross a singleton connecting edge. More generally (4) carries open differences through joins with nontrivial hidden interfaces, where separate tests at the children would discard essential information.
* **Sums.** For a nonnegative mixture on one tree concatenate the vectors scaled by square roots of the coefficients. Output counts and rank bounds add. To reuse one pair of coordinates run the combined test including pairs crossing mixture choices.
* **Slicing.** One may first fix hidden labels on any supplied edge set $C$. If each restricted support passes, concatenate the resulting vectors over the at most $`L=\prod_{e\in C}r_e`$ assignments. This costs at most $2L$ outputs and joint rank $`2Lr_e`$ on each original edge, with the factor $`r_e`$ replaceable by one on a fixed edge. The test work multiplies by at most $L$. No optimal slicing algorithm is claimed.

For a single support with $n$ leaves and maximal edge size $r$ including the dummy edge, realification uses at most $2r$ coordinates per edge and constant work per complex product and addition. For Boolean leaves, a dense real vertex uses $`O(r^3)`$ edges. For each real output, form a **separate explicit square** by pairing the two copies' coordinates at corresponding edges and multiplying corresponding leaf tables. A dense paired vertex uses $`O(r^6)`$ edges. This gives $`O(Lnr^6+L)`$ total edges including the root sum, even without cross-output sharing. With larger finite alphabets add the storage of the listed leaf tables and their pairwise products. We count exact real constants as in the circuit question. A dyadic multiple of $`\pi`$ specifies a root of unity symbolically. The argument gives no bound for expanding its coordinates into a rational-only circuit.

To use a smooth monotone structured Boolean circuit with $S$ edges, take one hidden index for each gate of a scope. At a singleton evaluate its table. At an internal scope expand same-scope sums into coefficients on pairs of child gates by adding along the sum DAG, retaining nonnegativity. Select the root gate. This yields $`r\le S+1`$ for the reachable circuit. The test sees the resulting support, so a successful instance obtains the stated output with its actual weights. The necessity direction applies to freely varied table weights. Ties introduced by the original circuit can make the criterion stricter than required. The tree used for the construction is one admissible choice among all allowed trees.

## A matched pair with the same cut ranks

Take labels $`0,\ldots,6`$ modulo seven. Let $F$ comprise the seven translates of $`\{0,1,3\}`$ and $G$ their negatives. Let $H$ be $F$ with labels zero and one transposed. Every pair of labels lies on one line of each system, by the six distinct nonzero differences in the first triple. The systems $`F,G`$ have no common line.

Each of three observed variables selects a line in its system. The two sources use $`(F,G,F)`$ and $`(F,G,H)`$. A hidden label is copied to all three leaves through equality tensors. Require every chosen line to contain that label. Give every supported entry weight one for the cut comparison. There are seven possible terms. No input allows three labels, since its first two lines differ. Each of the 21 label pairs occurs together on exactly one word. Counting $`7\cdot 3^3`$ term occurrences gives 147 single-label words in both examples. An index vector fixed **per label** and required to work for all weights would need seven orthogonal directions because every pair meets.

At each of the three splits, the one-letter incidence matrix has Gram matrix $`2I+J`$ where $J$ is all ones. The two-letter product columns have Gram matrix $`8I+J`$ by multiplying intersections. Both have full column rank seven. Thus the ordinary and nonnegative probability ranks both equal seven on every principal cut. Each cut separately has a seven-term local witness. Each hidden pair differs on one connected set. The joint phase test distinguishes the two sources.

**No angles on the first support.** Orient label pairs by $`a\to b`$ when $`b-a`$ belongs to $`\{1,2,4\}`$ modulo seven. This orients every line of $F$ and $G$ cyclically. Sum the 21 equations (2) with differences taken in these directions. Every incidence of a label and line cancels once positively and once negatively. The internal equality entries also cancel since every label has equal indegree and outdegree. The right hand side is $`21/2`$, a contradiction modulo one.

**Eighth roots on the second support.** Quarter turns would make (2) a binary system with right hand side one. Each label-line incidence occurs twice and each hidden label six times. Their sum contradicts the odd equation count. The following table gives feasible leaf phases in multiples of $`\pi/4`$. Within each triple the three digits correspond to the three displayed labels. Use zero internal phases.

| Line in $F$ | Phases | Line in $G$ | Phases | Line in $H$ | Phases |
|---|---|---|---|---|---|
| 013 | 120 | 015 | 300 | 013 | 000 |
| 026 | 220 | 023 | 120 | 024 | 300 |
| 045 | 320 | 046 | 020 | 056 | 000 |
| 124 | 220 | 126 | 200 | 126 | 000 |
| 156 | 020 | 134 | 000 | 145 | 000 |
| 235 | 220 | 245 | 000 | 235 | 000 |
| 346 | 200 | 356 | 000 | 346 | 000 |

For each pair the three digit differences sum to two modulo four. Thus one common pair of real amplitudes works for every weight assignment. The two supports match on all single cuts in the stated rank sense. Failure on the first support concerns this local transformation alone. In fact a scalar pointwise square root of either three-letter tensor fits edge ranks at most seven by the sizes of the cuts. A redesign can therefore beat the test. To realize the phase comparison on bits, encode a letter by three bits and attach a deterministic table subtree selecting one of seven letters, rejecting the eighth. There is one extension per supported leaf entry. Its phase folds into that entry, and conversely any original phase can be placed at the selector. The cut comparison above is on the original three alphabets.

## Why order matters for noncommuting factors

The simple connected test does **not** extend verbatim to ordered quaternion products on arbitrary branches. Put one free binary label $c$ on the edge from the root to its right leaf. Put another $d$ on an edge within the left child subtree, separated from $c$ by a singleton edge. Use unit weights and fix all symbols. In preorder let the root supply $`\mathbf j^c`$, the left child $`\mathbf i^d`$ and the right leaf $`\mathbf k^c`$. Other factors are one. The four products are $`1,\mathbf i,\mathbf j\mathbf k,\mathbf j\mathbf i\mathbf k`$, hence $`1,\mathbf i,\mathbf i,1`$. Flipping either single component gives orthogonal values for every setting of the other. Nevertheless the squared norm of the sum is eight and the mass is four. The common exterior in the commuting proof cannot be factored out this way. The last-excursion grouping in [the train proof](train.md#why-single-intervals-decide-1) requires its linear ordering.

## Scope and checks

Run `python3 -B tree.py` here. The script tests both line systems and their explicit phases, the quaternion control, a product with $`2^{32}`$ labelings per word, 200 four-leaf supports at each of three precisions against direct enumeration, and 300 modular systems against exhaustive search. The comparison found 75 feasible and 125 infeasible supports at each tested precision. On feasible small supports, integer arithmetic modulo the cyclotomic polynomial checks the squared norm at every word for one deterministic weight assignment. The large product only exercises recognition. During testing the enumeration oracle initially compared postorder positions to node numbers. The corrected oracle orders hidden states by node number.

[Phase.lean](Phase.lean) proves the local switch identity and the squared-norm sum for a finite family given an involution with the stated factorization and phase relation. It uses Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Both declarations passed `--trust=0 -DwarningAsError=true` with only `propext`, `Classical.choice` and `Quot.sound`. Tree combinatorics, module recognition, angle construction, lower bounds and costs are hand proofs. Independent review and priority remain open.
