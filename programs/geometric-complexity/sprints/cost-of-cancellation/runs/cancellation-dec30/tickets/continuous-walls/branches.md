# One set of multipliers across incompatible splits

Use [the contact setup (1)–(4)](contact.md), at any positive contrast, however small. Let a parent contact $F$ have the same mixed block of $p'$ left and $q'$ right labels, both at least two, at each of $t'$ selectors. Other blocks and their positions can vary. This includes the whole price cone. Put $h=p'q'$.

**Author bound.** Choose **one** patch $f$ over $F$. There is a fixed compensation of the totals for changes in the $h$ weights of the block, described below. Take any linear representation (4) of these changes, with matrix $B$ of size $`|I_f|\times h`$. Thus the row $B_\ell$ is a linear functional on weight changes. For each of the $t'$ selectors, test all $h$ refinements peeling an opposite pair from the front of the block. For each refinement choose any child patch and any lifted direction realizing its new comparison in that patch. No compatibility of the chosen patches is required.

At **each** selector one can assign the $h$ refinements to different rows of $I_f$, with the following two properties.

* Each assigned row leaves the tight set at that child, and evaluates nontrivially on the chosen direction there.
* The $h$ assigned rows of $B$ are linearly independent.

For **any** such assignments, let $J_k$ be the rows assigned at least $k$ times, counting different selectors. Then

```math
 \mathrm{rank}\,B_{J_k}\ge h-\frac{(k-1)|I_f|}{t'} .                 \qquad (16)
```

In particular if all these sizes are balanced and $b=O(D\log D)$, a **linearly independent** family of $\Omega(D)$ rows in this **one** representation must each serve $\Omega(n/\log n)$ different selectors, with each use witnessed by a one-step refinement. If a row can serve at most $k$ selectors then $bk\ge t'p'q'$. No probability, bit cost, regularity of the given factors or bound on the lift of the addition is used.

## A square matrix at each selector

Vary the internal weights by $Y$ at fixed scale. At the indicated selectors split the variation of each internal edge in proportions $\theta,1-\theta$ to the left and right respectively, where $\theta=1/(2q')$. Elsewhere keep any one compatible split of each varying edge. The resulting linear map $u(Y)$ takes values in $W_F$ since every prefix equality is preserved and the internal zero-sum directions are free. The representation $B$ can be obtained by interpolating the supplied optimal row functions on a basis of prices exposing $f$. It is fixed once for all selectors and children, even if the samples are in a very small open patch.

At selector $i$ the split into the pair $a,j$ and its complement in this block increases the codimension by one, since both new blocks are connected. Write $S$ for the earlier blocks followed by the pair. The new form gives

```math
 C(Y)_{aj}=L_{i,S}(u(Y))
   =\theta\sum_{k}Y_{ak}+(1-\theta)\sum_{c}Y_{cj}-Y_{aj}.             \qquad (17)
```

This map is invertible. Decompose matrices into constants, centered row effects, centered column effects and matrices with zero row and column sums, by subtracting averages. The four eigenvalues in order are $\theta q'+(1-\theta)p'-1$, $\theta q'-1$, $(1-\theta)p'-1$ and $-1$. All are nonzero. A half split could lose rank at size two.

For each chosen child patch $g$ take a direction $d$ in the direction space of its entire lifted preimage projecting to $`L_{i,S}`$, possible by (2). Put $a_\ell(d)$ in column $\ell$ of row $(a,j)$ of a matrix $R_i$, for $\ell\in I_f$. This entry vanishes if $\ell\in I_g$. Pairing (4) with those directions gives the simultaneous identities

```math
                       C=R_i B \qquad(1\le i\le t').                   \qquad (18)
```

Expand the nonzero determinant in the rows of $C$, each a linear combination of the rows of $B$. Some term has nonzero coefficient and nonzero determinant. The indices in this term give the assignment. In particular the selected product for each comparison is nonzero as a functional of $Y$. Among all selectors combined, indices outside $J_k$ occur at most $`(k-1)|I_f|`$ times. One selector has at most the average number of these occurrences. Its remaining assigned indices are independent, proving (16). Take $`k=1+\lfloor ht'/(2|I_f|)\rfloor`$ for the stated consequence.

## Scope

The disjointness in [the flag test (5)–(8)](flag.md) is within a compatible chain. Here the whole family of children is **incompatible** even at one selector. Two disjoint opposite pairs require opposite payments on the edges between them. The argument forces simultaneous rank in the rows reused across selectors. Equations (18) considered alone allow $B=C$ and every $R_i$ equal to the identity. They cannot by themselves make these uses additive. That example only satisfies the displayed matrix identities. It supplies no compatible preimages, optimal multipliers or factorization on all prices. Both tests apply to one physical positive lift, including the outer realization of a common numerical table.
