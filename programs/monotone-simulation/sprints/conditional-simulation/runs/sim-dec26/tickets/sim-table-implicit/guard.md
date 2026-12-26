# When the count can be omitted on the native interval

There is a difference between computing [the full mask union (1)](implicit.md) everywhere and computing the right answer **on the interval**. For native HC, the latter permits a stronger simplification. This argument depends on the edges *outside* the chosen set remaining positive.

## Exact threshold for a uniform guarantee

Let $`k=\lceil v/2\rceil`$, $`d=k-2\ge1`$, $`n=\binom v2`$ and define

```math
b=\binom d2,\qquad M=dv-\binom{d+1}2,\qquad
\ell(e)=\max\{0,\lfloor(e-b)/d\rfloor\}.
```

Suppose $`b\lt w\le M`$. This covers the entire central third for large $v$ since $`b/n\to1/4`$ and $`M/n\to3/4`$. Write

```math
m_* = n-w+1-\binom{\ell(w-1)}2 . \qquad (9)
```

Fix any set $N$ of $m$ raw edges. Write $`p=x\setminus N`$. Suppose a frozen answer $H$ is increasing in the outside coordinates for each fixed assignment inside $N$, and correct on the interval starting at $w$. If $`m\lt m_*`$, then

```math
\bigvee_{z\subseteq x\cap N} H(p\cup z) \qquad (10)
```

agrees with HC on that interval. Thus the count indices and the threshold in (2)–(3) of [the compiler](implicit.md) may be dropped for this purpose. One still needs each chosen high bit to be permitted by the actual input and all occurrences to agree. Combine the two child entries by AND at the common bag assignment and OR over its extensions. The same induction gives size $`P+O(2^{t+1}(B+L+m))`$. For the one-sided variant it suffices that each accepted graph in the interval is true and all true first-weight graphs are accepted. Use positivity of (10) for completeness in that case.

The threshold is sharp **over sets of the specified size and signed answers**, already for a two-weight interval under the ordinary size hypothesis. It is not a necessity for a particular source. The [proof-by-proof version](proofs.md) can apply even when the union of negative labels is much larger. Also, (10) need not equal (1) below the interval. For instance one can OR a fixed clique conjunction into a correct answer. The unguarded test accepts that bare clique, whereas (1) vanishes below $w$.

For any $w$ in the central third, $`\ell(w-1)\le (5/12+o(1))v`$. Hence $`m_*/n\ge 23/144-o(1)`$. In the strict interface of [the endpoint bound](endpoints.md), polynomial size after (4) forces $`m=O(\log^2 n)`$. So the threshold is automatically met there. This conclusion need not apply after allowing unrestricted outside reads of the chosen labels.

## Count the missing edges that immediately create a clique

For a graph on $v$ vertices with $e$ edges containing no $k$-clique, call a missing edge *saturating* if adding it creates a $k$-clique. For $`b\le e\lt M`$ the **maximum** number of such edges is exactly

```math
\binom{\ell(e)}2. \qquad (11)
```

The upper bound holds for all $e$. We give the argument because the minimum size $M$ of a maximal clique-free graph by itself would give a weaker count. Compare [Erdős, Hajnal and Moon, 1964, Theorem 1](https://users.renyi.hu/~p_erdos/1964-02.pdf#page=2). We use the rigidity-matrix idea of Kalai, *Weakly saturated graphs are rigid*, 1984, pp. 189–190, also described in [Dubin and Peled, Section 2, Theorem 2.1](https://arxiv.org/pdf/2612.01128#page=5). The rank estimate needed here is derived below.

Assign vertex $i$ the real point $`p_i=(i,i^2,\ldots,i^d)`$. Any $`d+1`$ points are affinely independent by the Vandermonde determinant. For an edge $ij$ use a row with block $`p_i-p_j`$ at vertex $i$, the opposite block at $j$ and zero elsewhere. On any $`d+2`$ vertices take a nonzero affine dependence with coefficients $`\lambda_i`$. Every coefficient is nonzero by independence of smaller sets. The complete graph's rows on them have a dependence with edge coefficients $`\lambda_i\lambda_j`$. Indeed the sum at vertex $i$ vanishes because both $`\sum_j\lambda_j`$ and $`\sum_j\lambda_jp_j`$ vanish. Thus adding **all** the saturating edges does not increase the row rank, since each new row is already spanned by original rows.

For any graph with $a$ edges and row rank $R$, we claim

```math
a-R\le \binom{\ell(R)}2 . \qquad (12)
```

Deleting a vertex of degree $g$ drops rank by at least $`\min(g,d)`$, by projection to that vertex's block. This uses independence of any at most $d$ differences to distinct neighbors. The drop is at most $g$. Induct on vertex count, starting with the empty graph. Delete a vertex of **minimum** degree $g$, leaving rank $`R'`$.

If $`g\lt d`$, the excess of edges over rank is unchanged and $`\ell(R')\le\ell(R)`$. If $`g\ge d`$, delete vertices successively for $g$ steps to lower bound the original rank. After $i$ deletions all remaining degrees are at least $`g-i`$. Consequently

```math
R\ge\sum_{i=0}^{g-1}\min(d,g-i)=dg-b=b+d(g-d+1).
```

So $`g-d\le\ell(R)-1`$. After just the first deletion, $`R'\le R-d`$ and $`\ell(R')\le\ell(R)-1`$. Adding the vertex back increases the excess by at most $`g-d`$. Use Pascal's identity to get (12).

Apply (12) to the graph after adding the saturating edges. Its rank is at most $e$, so the number added is at most $`\binom{\ell(e)}2`$.

For equality when $`b\le e\lt M`$, use a complete core of $d$ vertices and $`\ell(e)`$ independent leaves each seeing the whole core. Join one further vertex to exactly $`e-b-d\ell(e)\lt d`$ core vertices and isolate the rest. The further vertex fits since $`M=b+d(v-d)`$. The graph is clique-free at order $`d+2`$. Every pair of full leaves is saturating, attaining the bound. In particular (11) is attained even before any iterative additions.

## Apply the count, including its first failure

At weight $`e\lt w`$ a no graph has at least $`n-e-\binom{\ell(e)}2\ge m_*`$ missing edges that preserve a no answer individually. When $`m\lt m_*`$, at least one of these is outside $N$. Iterate to reach weight $w$, recomputing the available edges after each addition.

Suppose now a no input $x$ in the interval passes (10) via $`y=p\cup z\subseteq x`$. Then $y$ is also a no input. If $`|y|\ge w`$, this contradicts soundness directly. Otherwise extend it as above without changing $z$. Since $H$ is increasing in those outside bits, it accepts a no input at $w$, again impossible. The test needs no circuit for finding such extensions. On true inputs use $`z=x\cap N`$ for the exact version.

For sharpness take the extremizer $S$ at $`e=w-1`$ and let $N$ be exactly its $`m_*`$ safe missing edges. There is at least one because $`e\lt M`$ and the construction has a partially joined vertex. To any positive circuit correct on the desired interval append by OR the term

```math
\left(\bigwedge_{i\in S}x_i\right)\land
\left(\bigwedge_{i\in N}\neg x_i\right). \qquad (13)
```

On that interval this term implies a clique. It demands $S$ and at least one additional edge, which must be saturating. But at $`x=S\cup\{i\}`$ with $`i\in N`$, the graph is false at $w$ while (10) accepts via $`z=\varnothing`$. Formula (1) would reject this choice by its count. Larger choice sets can include more labels without preventing this witness. Under the ordinary hypothesis [the fixed-width construction](sharp.md#freeze-only-an-interval) supplies the initial positive circuit, and [the two retained gates](controls.md) give a full ordinary source. The example tests omission of the guard on the interval. It does not claim that the large choice set admits the narrow decomposition.
