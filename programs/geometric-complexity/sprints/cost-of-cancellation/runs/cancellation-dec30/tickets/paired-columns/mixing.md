# How much can a rectangle distinguish two crossing counts?

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

Take even $n$ large, an odd $t$ between $n/8$ and $n/3$, a uniform $t$-set $U$ and a uniform perfect matching $M$ of the complete graph. For a rectangle $E$ of these sets and matchings, let $`\rho`$ be its probability under independent draws. Write $`\mu_h`$ for the uniform law on pairs with $h$ edges crossing the cut of $U$, and $`p_h=\mu_h(E)`$. All odd $`1\le h\le t`$ are possible. There is an absolute $C$ with

```math
|p_a-p_b|\le C|a-b|\sqrt{\rho/n^3},
\qquad |p_a-\rho|\le C\sqrt{\rho/n}. \qquad (1)
```

The second estimate follows by averaging the first over independent crossing counts. The gain for **nearby** layers, including one and three crossings, is important.

## The operators on subsets

Use uniform probability norms on each space. Let $`T_h`$ send a function $f(U)$ to its conditional mean given $M$ in layer $h$. Both marginals are uniform by symmetry. Write $`D=T_a-T_b`$. We prove $`\|D\|_{2\to2}\le C|a-b|/n^{3/2}`$, which implies (1) by pairing the two indicators. Assume $`a\ne b`$.

Let $`V_j`$ be spanned by indicators $`1_{S\subseteq U}`$ for $j$-sets $S$, for $`0\le j\le t`$. The spaces are nested by summing over one-element extensions, and $`V_t`$ is the whole space. The positive self-adjoint operator $`D^*D`$ commutes with permutations. Its value on an indicator of $S$ depends only on $`i=|S\cap U|`$. Expand that function of $i$ in $`\binom i l`$, $`0\le l\le j`$, which are sums of inclusion indicators of subsets of $S$. The top coefficient depends only on $j$. Thus the operator is scalar modulo $`V_{j-1}`$ on $`V_j`$, and by self-adjointness is scalar on $`V_j\cap V_{j-1}^{\perp}`$. It kills constants. The same scalar decomposition applies to $`T_h^*T_h`$.

For $`j\ge1`$ take $2j$ distinct marked vertices in pairs $`(a_i,b_i)`$ and use

```math
f(U)=\prod_{i=1}^j(1_{a_i\in U}-1_{b_i\in U}).
```

This is in $`V_j`$, nonzero and orthogonal to $`V_{j-1}`$ by swapping a marked pair missed by any lower indicator. Thus one such test computes the eigenvalue on each successive space. This is the two-row subset decomposition, derived here to make the normalization explicit.

## Low degrees

Take $`j\le100\log_2 n`$. There is a constant $`c\gt0`$ with $`\|f\|_2^2\ge c^j`$ for all large $n$, by prescribing the first vertex of every pair inside and the second outside, revealing membership sequentially. Each required conditional probability is bounded below by a constant.

For fixed $M$ both $`T_a f`$ and $`T_b f`$ vanish unless the marked vertices contain at least $`\lceil j/2\rceil`$ whole edges of $M$. Indeed otherwise some marked pair has both partners outside the marked set. Swap the two marked vertices and simultaneously their unmarked partners. This preserves $M$ and the conditional law and negates $f$. Under uniform $M$ the exceptional probability is at most

```math
(4j^2/n)^{\lceil j/2\rceil}
```

for large $n$. Choose the required edges in at most $`(2j^2)^{\lceil j/2\rceil}`$ ways. For disjoint edges the successive probabilities are at most $2/n$.

For every $M$, couple the two laws of $U$ by starting with the smaller crossing count and changing $`|a-b|/2`$ uniformly chosen whole inside edges and as many whole outside edges to crossing edges with fair orientations. The counts permit this, and invariance under permutations preserving $M$ gives the required uniform law. Each edge has probability $`|a-b|/(n/2)`$ of change by symmetry. The product $f$ is unchanged unless one of at most $2j$ incident edges changes. Hence $`|(Df)(M)|\le8j|a-b|/n`$.

Together these bounds give

```math
\frac{\|Df\|_2^2}{\|f\|_2^2}
\le\frac{64j^2|a-b|^2}{n^2}c^{-j}(4j^2/n)^{\lceil j/2\rceil}
=O(|a-b|^2/n^3).
```

For $j=1,2$ this is immediate. For larger $j$ absorb $`c^{-j}`$ into the base using $`c^{-2}`$ for $`c\le1`$ and bound the power by its square, leaving $`O(\log^6 n/n^2)`$ inside the estimate before the outside factor $`|a-b|^2/n^2`$.

## High degrees

For $`j\gt100\log_2 n`$ bound the eigenvalue of $`T_h^*T_h`$ directly. For fixed $M$ give its $n/2$ edges independent statuses, inside, outside or crossing, with probabilities proportional to the counts

```math
(t-h)/2,\qquad(n-t-h)/2,\qquad h.
```

Orient crossings fairly and independently. Conditioning on the three exact counts gives the conditional law of $U$. This event has probability at least $`(n/2+1)^{-2}`$ by first counting crossings and then inside edges among the rest. Each binomial is evaluated at its integer mean, a mode, including degenerate cases.

The marked pairs contain a subcollection of size at least $j/3$ using disjoint sets of matching edges. Each pair can conflict with at most two others. Before conditioning, each such pair has probability at most $2/3$ to split across the cut. For the same matching edge this is $`2h/n\le2/3`$, and for different edges it is $`2(t/n)(1-t/n)\le1/2`$. These splitting events are independent on the subcollection. Thus uniformly in $M$,

```math
|(T_h f)(M)|\le(n/2+1)^2(2/3)^{j/3}.
```

Evaluate $`T_h^*T_h f`$ at a set with $f=1$. The adjoint is conditional averaging in the other direction, so this bounds the eigenvalue itself by $`o(n^{-3})`$. Apply the triangle inequality to $`T_a-T_b`$ on this space. Combining all degrees proves (1).

## An exact rank consequence using the three-layer witness

There is a direct exact consequence on the sizes of [Rothvoß, v4, Section 3 and Lemma 7](https://arxiv.org/pdf/1311.2369v4#page=7). Take $k=501$, large odd $s$, $n=3s(k-3)+2k$ and $t=(s+1)(k-3)/2+3$. Consider the nonnegative rank $r$ on $E$ of the matrix with entries $(h-1)/2$ at crossing count $h$. Extend by zero. Every rank-one term vanishes at one crossing and is bounded by $n$ everywhere. Integrating its positive row and column superlevel rectangles separately in the cited inequality gives

```math
p_3\le \frac{400}{k^2}\,\frac{k-1}{2}\,p_k + nr\,2^{-\delta s}
```

for fixed $`\delta\gt0`$. Indeed each rectangle avoids one crossing, and the product of the two integration lengths is the maximum of that term. This step uses a published rectangle estimate, not just the full-matrix rank conclusion.

If $`\log r=o(n)`$, the coefficient is below $1/2$. Using the first comparison in (1) gives $`p_3=O(\sqrt{\rho/n^3})+2^{-\Omega(n)}`$. By the second, $`\rho=O(1/n)`$ and then $`p_1=O(1/n^2)`$. The same holds at sufficiently small positive exponential rate. [Layers.lean](Layers.lean) also checks the constant gap when $`p_3\ge3\rho/4`$ and $`p_k\le5\rho/4`$. This direct proof needs the exact zero layer. The shift requires a different argument.

**Removing the size restriction.** Use any sufficiently large even outer size $n$ and odd $t$ between $n/8$ and $n/3$. For the inner instance take the largest $`N=3s(k-3)+2k\le n/4`$ with $s$ odd, and its prescribed odd size $`t'=(s+1)(k-3)/2+3`$. Then $`N=\Theta(n)`$ and $`t'\le t`$ for large $n$. Extend a perfect matching by fixed dummy pairs, and extend each row by $`(t-t')/2`$ whole dummy pairs. This fits and preserves the crossing count. For each simultaneous relabeling of the outer vertices, pull back the restricted rectangle and its factorization to the inner instance. Apply the displayed three-layer inequality separately with error $`Nr\,2^{-\delta s}`$. On averaging over relabelings, every input pair is uniform in the outer layer at its own crossing count. Hence the same inequality holds for the outer probabilities with exponentially small error for subexponential $r$. No bound on the rank of an average is used.
