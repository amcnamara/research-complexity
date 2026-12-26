# Moving both endpoints without losing the path

We want one network for every [sparse system](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md), even if all its paths are crowded into a small part of the logical graph. A single word of permutations will move **all** vertices of a path. Different paths may take different words. The key is to disperse point locations by column operations on a matrix while the unit graph acts by row operations. This keeps successive images in a fixed graph of bounded degree after rounding. [Load bounds](load.md) will pay for routing along this graph.

## Scale and digit coordinates

Keep $`b=\lfloor\log_2 h\rfloor`$, $`t=\lfloor\delta h/b\rfloor`$ for fixed $`0\lt\delta\lt1`$, $`r=\lfloor\sqrt{b/C}\rfloor`$ and $`n=r^2`$ sites per copy, with the [same split count and slots](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). Use $`D_0=\log_2 b`$, $`J=\log_2 D_0`$ and $`L=\lceil C_0J\rceil`$ for any fixed positive $`C_0`$. Take either all $t$ copies together or one copy alone. Write $T$ for that count and $`N=Tn`$. All bounds hold for sufficiently large $h$.

Use the integer parameters

```math
s=\lceil 2^{22}\log_2 J\rceil,\qquad
w=2^{s+6},\qquad Q=w\lceil \sqrt r/w\rceil .
\qquad (1)
```

In particular $w$ is polynomial in $J$ and $`Q/\sqrt r\to1`$. For a representative $`0\le x\lt r`$, form a row of two residues modulo $Q$,

```math
d(x)=\big(\lfloor Qx/r\rfloor,\ \lfloor Q^2x/r\rfloor\bmod Q\big).
```

The two entries encode the integer $`\lfloor Q^2x/r\rfloor`$ in base $Q$, so the map is injective. Encode a site $`(x,y)`$ by the two rows of $`A=(d(x),d(y))`$. If using all copies, also encode the copy number by any injection into a pair of residues modulo $`Q'=w\lceil\sqrt t/w\rceil`$.

Let $`\Omega`$ be the entire product of the four or six residue spaces, including unassigned points. Partition it into boxes by cutting **each** coordinate into consecutive intervals of length $w$. With $`j=4`$ or $6$ coordinates each box has $`V=w^j`$ points, $`N\le|\Omega|\le2N`$ eventually and $`\log_2 V=O(\log J)`$. Although the degree of this polynomial in $J$ is large, the number of boxes is at most $`2N/V`$.

## The walk

In the four matrix entries use six permutations.

* Apply one of the two unit linear shears to **both rows** by right multiplication. Each shear adds one column to the other.
* Translate any one entry by one.

When copy coordinates are present include the four analogous single-row permutations on that pair, acting independently of the matrix. Write $g$ for the number of listed permutations, $`g\le10`$. Take the lazy walk holding with probability one half and otherwise uniformly choosing one of the $`2g`$ listed moves and inverses. The same instruction acts on every member of a path. The copy coordinates along it remain equal.

Write $K$ for this walk operator and take uniform measure. We use

```math
\|Kf\|_2\le\rho\|f\|_2\quad(\mathbb E f=0),
\qquad \rho=1-2^{-16}.
\qquad (2)
```

Indeed use the [relative shear and translation inequality](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/RelativeShearTranslation.lean#L172-L176) with [the specified moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/RelativeShearTranslation.lean#L102-L110). For one row, treating the other coordinates as spectators, it bounds the mean conditional variance in that row by 512 times the sum of mean squared differences along its two shears and two translations. The other row moves by those same shears as a spectator, and stays put under the two translations. Apply this also to the independent copy row if present. The sum of the mean conditional variances bounds the total variance from above, as is seen by expanding in a product orthonormal basis containing the constants in each row. Each nonconstant term is counted for at least one row. Each permutation is counted at most twice. Thus

```math
\mathrm{Var}(f)\le 1024\sum_P\mathbb E|f(Px)-f(x)|^2
=4096g\langle f,(I-K)f\rangle .
```

The sum is over the $g$ forward moves. The operator is symmetric and has nonnegative spectrum by laziness. This proves (2) since $`4096g\lt2^{16}`$. The use of the spectator is important. Independent shears of the two matrix rows would break the next property.

## Two fixed graphs on boxes

For one walk step, the image of any box meets at most $`2^{24}`$ boxes, with the same bound for predecessors. Each coordinate is a signed sum of at most two interval entries plus a translation, meeting at most four intervals cyclically. There are at most 21 instructions and at most six coordinates.

For an edge of the logical unit graph, with its orientation chosen in either direction, the two encoded matrices satisfy

```math
A'=H A+E\pmod Q,\qquad \|E\|_{\max}\le 6 ,
```

where $H$ adds or subtracts one row to or from the other. Indeed in a changed coordinate the original operation is $`x\mapsto x\pm y+c\bmod r`$ with $`|c|\le1`$. The floor errors and $`Q^2/r\le2`$ give the bound in each digit. Subtracting a multiple of $r$ changes the floors by multiples of $Q$ at both scales. No divisibility of $r$ is assumed.

After any common word of length $s$ the matrices are $`A M+U`$ and $`A'M+U`$ with the same $M,U$. In integer representatives of the transformations, every column of $M$ has absolute sum at most $`2^s`$, and $`\|U\|_{\max}\le2^s`$ by the row recurrences starting at zero. Hence

```math
A'M+U=H(AM+U)+EM+(I-H)U\pmod Q,
\qquad
\|EM+(I-H)U\|_{\max}\le7\cdot 2^s\lt w .
\qquad (3)
```

Join two boxes if their copy intervals agree and some matrices in their respective matrix boxes satisfy the relation of (3) with error entries of absolute value at most $w$ for one of the four $H$. Include stays. Each source interval pair yields a sum or difference interval of length at most $`2w`$, enlarged by $w$ on either side. For the reverse direction use $`H^{-1}`$ and error bound $`2w`$. Even allowing eight intervals per matrix coordinate and all four choices, the in- and out-degrees are at most $`2^{24}`$. This second graph is independent of the routing words. All successive images of every logical path use its edges. The second graph may include many other transitions. We will set the switches to use only the prescribed ones.
