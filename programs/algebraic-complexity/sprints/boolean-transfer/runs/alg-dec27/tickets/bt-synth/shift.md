# One edge exchange changes the cost of restricting the left factors

**SYNTH → SHIFT, via the supervisor.** The unlifted Tseitin coefficient tensor has an exact connection to ordinary Boolean parity. Every split of the edges gives a restriction with possible repetitions of the shifted odd versus even Hamming matrix. If both subgraphs are connected and spanning, it gives that whole matrix up to repetitions. Its unrestricted nonnegative rank is linear, uniformly over positive shifts.

There is a substantial cost to requiring left factors to be close to affine **in the original edge bits**. On a single graph of maximum degree at most six, exchange one edge from each side. Both matrices agree up to row and column permutations and both require at least $n$ additional dimensions beyond edge-affine functions. At that minimum the widths can be $`2^{n-1}`$ and at most $4n-7$, respectively. This is a hand derivation for every $`n\ge6`$. [Finite controls](replay.py) and [a Lean transport lemma](Transport.lean) cover parts of the argument.

## The Boolean comparison

Use the [program convention](../../../../../../STRATEGY.md) with yes rows and no columns. [Hrubeš, *On ε-sensitive monotone computations*, 2020](https://doi.org/10.1007/s00037-020-00196-6), [§2.2 and Theorems 2.3, 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6), uses the transpose. For a nonconstant Boolean function on $N$ bits write $M$ for ordinary distance on this rectangle. A changing edge makes the largest admissible shift one. Over the nonnegative reals,

```math
R=\min_{0\lt\epsilon\le1}\mathrm{rank}_+(M-\epsilon J)
\le O(C(f)+N),\qquad R-2N-1\le\mathrm{sep}(f)\le R.
```

Here $C$ counts ordinary Boolean circuit gates and $`\mathrm{sep}`$ minimizes extension complexity over separating polyhedra. The result is published. Formula size at unit shift (Proposition 2.2), monotone separation with oriented distance $`\sum_i x_i(1-y_i)`$ (Theorem 3.16), and prescribed restrictions on factors have different hypotheses. For $`0\lt\eta\lt\epsilon`$, adding $`(\epsilon-\eta)J`$ costs at most one term. Thus a small-shift upper bound can defeat the proposed lower bound even if a larger shift is hard.

## The exact map

Take a loopless graph on $n$ vertices with an odd charge vector $c$. Split its edges into $L,R'$ and assign bits $u,v$ on them. Let $`\partial`$ take the parity of selected incident edges at each vertex. A violation occurs when the two bits below disagree,

```math
x=c\oplus\partial_L u,\qquad y=\partial_{R'}v,\qquad
T^\epsilon(u,v)=|x\oplus y|-\epsilon=P^\epsilon(x,y).
```

The bars count ones. Each selected edge contributes twice, so $x$ is odd and $y$ is even. For any component, the attainable boundary vectors have even weight there. All such vectors occur, by pairing their ones along paths and taking symmetric differences. Consequently the entire odd and even classes occur exactly when the corresponding subgraphs are connected on all vertices. Every nonempty fiber of a given map has the same cardinality by linearity before translation. Copy factors in one direction and choose one representative per fiber in the other. This proves exact preservation of nonnegative width on the image, also with any bound on the real rank of the left factor matrix.

For an explicit upper bound put $`a_i=x_i\oplus y_i`$ and let $`t_i`$ be the parity of the first $i$ disagreements. As integers,

```math
a_i=t_i-t_{i-1}+2t_{i-1}a_i,\qquad
P^\epsilon=1-\epsilon+2\sum_{i=2}^{n-1}t_{i-1}a_i .
```

Indeed $`t_0=0`$, $`t_n=1`$ and neither endpoint can contribute a downward transition. Each product tests two disagreements between local bits (previous prefix parity and current bit). Grouping by the four possible pairs on the left gives four nonnegative rectangles. Thus for $`n\ge3`$ every such flattening costs at most $4(n-2)+1$ terms, with no degree or expansion assumption. For the full matrix the real rank is $n+1$. In sign coordinates it is a constant $`n/2-\epsilon`$ minus one half the sum of corresponding sign products. The constant and the $n$ singleton signs are mutually orthogonal on each parity class under uniform measure. A nonempty proper character has mean zero by flipping one inside and one outside bit.

[Part, arXiv:2611.01055v1, 31 October 2026](https://arxiv.org/pdf/2611.01055v1), Theorem 3.33 and Corollary 3.34, already proves an $`O(n^3)`$ upper bound for every split at bounded degree, via a mixed-product-depth-zero formula. We only count nonnegative summands here. The map requires the partial parities to be local to the two sides. It does not address the selector lift in Corollary 3.37.

## What an affine restriction actually preserves

For a free space of row functions $D$, charge the columns of a nonnegative left factor $U$ by

```math
e_D(U)=\dim(D+\mathrm{col}(U))-\dim D.
```

This is the number of additional shared functions sufficient to express all columns modulo $D$, allowing signed coefficients. Use $D$ equal to affine functions of the raw left edge bits. This quotient definition matters when the matrix column space does not contain $D$. [Ashburn v2, 18 December 2026](https://zenodo.org/records/25365350), Proposition 1.4, uses the unshifted full cube on both sides, where the affine space is contained and the difference of dimensions suffices.

**Bridge rule.** Assume both sides are connected and spanning, with $`n\ge3`$. At every width and budget the edge factorization exists if and only if the full parity factorization exists with the same budget measured modulo the following space $B$ on odd rows. Take the constant and, for each bridge $e$ in the left graph, the parity sign of $`x\oplus c`$ on one shore of its deletion cut.

* Average each left factor uniformly over the fiber of $x$. Select a column representative for each $y$. Positivity and the product survive because all the rows averaged have identical products. Average the additional functions with the same operator. A nonbridge bit averages to one half by toggling a cycle containing that edge. A bridge bit equals the parity of the boundary on its shore, since every internal edge is counted twice. Thus affine functions average into $B$.
* Conversely pull factors back along both maps. Every bridge sign is one minus twice its edge bit. The free functions pull back to affine ones and the same additional functions suffice.

This observation came from the supervisor and also arose independently during the comparison. [Transport.lean](Transport.lean) proves the common factor transport step.

Write $b$ for the number of left bridges and $`\ell`$ for the number of left vertices of degree one. The $b$ signs are independent together with the constant because their pullbacks are different edge signs on a full cube. Let $A$ be the affine space on odd words. Every parity left factor spans $A$ by the rank computation. A singleton sign pulls back, up to sign, to the product of the edge signs incident at its vertex. These stars are nonempty and distinct by connectivity and $`n\ge3`$. The full-cube characters are orthogonal, so $`A\cap B`$ has dimension $`1+\ell`$. Exactly the leaf stars have degree one.

It follows that $`n-\ell`$ is the minimum feasible charge. Indeed $A$ alone already costs this much modulo $B$, and listing the matrix columns attains it. If $W(m)$ is minimum parity width allowing $m$ extra functions modulo $A$, and $E(d)$ is minimum width in the edge model, then for integers $`t\ge0`$,

```math
W(t+b-\ell)\ \le\ E(n-\ell+t)\ \le\ W(t).
```

For the first inequality the space $A+B$ adds $`b-\ell`$ dimensions beyond $A$, with room for at most $t$ more. For the second, adjoining $t$ functions to $A$ adds at most $t$ dimensions modulo $B$.

## A single exchange, same graph and matrix

Use vertices $`0,\ldots,n-1`$ for $`n\ge6`$. The common left edges are the consecutive path and $(0,2)$. The common right edges are all $(i,i+3)$ in range and $(0,4),(1,5)$. These form three residue paths joined into a tree. The two remaining edges are $(0,n-1)$ and $(n-3,n-1)$. Put one on each side. The graph is simple, has $2n+1$ edges and has maximum degree at most six by the two lists. Both left choices have $n+1$ edges, no leaves and a spanning path. Both right choices have $n$ edges and are connected. Thus the two matrices have four copies of every odd row and two copies of every even column. Both minimum charges are $n$.

**Wrap edge on the left.** The cycle with a chord has no bridges. At charge $n$, the parity factors on the left must all be affine, so the width is exactly $`W(0)=2^{n-1}`$. Here is the parity argument also used by SHIFT. Extend each such function affinely to the full cube. The product identity for column $y$ extends there too, since distance to a fixed Boolean word is affine and the odd words affinely span. At the even word $y$ it takes value $`-\epsilon`$, so some left function is negative there. No one left function can be negative at two distinct even words. Flip the same differing bit in both to get two odd words with the same midpoint. This contradicts nonnegativity at the odd words. Listing columns attains the bound. Strict positivity of the shift is essential.

**Other edge on the left.** Now two end triangles are joined by a path. Group the ordered coordinates into a first triple, $n-6$ singletons and a last triple. For a block with $h$ disagreements pay $`h+t_{\rm in}-t_{\rm out}`$, using the prefix disagreement parities just before and after the block. Payments sum to distance minus one. On either end triple this payment is $`h-(h\bmod 2)`$ since the initial parity is zero and the final parity one. For each of the eight possible right triple words, use its indicator times the corresponding payment on the left. The latter is affine in the three individual bits and their parity. The triple parity is available in $B$ up to a constant or complement, by the adjoining bridge.

Each interior singleton uses the four prefix rectangles above. The left indicators for two specified bits are linear combinations of the constant, their two signs and the product of these signs. That product is the next prefix sign. Both bounding prefixes are available from bridges. Hence every left factor belongs to $A+B$, costing exactly the forced $n$ dimensions. Including $`1-\epsilon`$ the width is at most

```math
2\cdot 8+4(n-6)+1=4n-7.
```

This separates a restriction on the original coordinates even for identical shifted matrices up to permutations. It gives no unrestricted Boolean lower bound.

## Verification and credit

[replay.py](replay.py) checks all 64 splits, eight odd charges and 64 words on the complete four-vertex graph, plus two cycles and a star on five vertices. For $`6\le n\le10`$ it checks both exchanges, the fiber averages, charged Walsh modes of signed column sums, every odd/even pair in the construction and the left factors' charged modes. At unit shift it counted 16 through 32 terms on the triangle side. The extra constant handles every smaller shift exactly. The exponential lower bound above is a proof by midpoint, independent of enumeration.

Run `python3 -B replay.py` here. From the repository's `lean/` directory run `lean ../programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-synth/Transport.lean`. With Lean 4.19.0 and `Std`, `#print axioms FactorTransport.fits_pullback_iff` reports `propext`. The theorem checks both directions at the same width and feature count assuming a positive linear retraction, column section and preservation of the two free spaces. The identification with real dimensions, the graph hypotheses, averaging rule, midpoint bound and exchange construction are hand proofs.

Credit SHIFT for the parallel parity width and prefix tests. Credit the supervisor for the bridge rule. The exchange construction and dimension comparison are deductions here. Independent review and priority are open.
