# A budget restricted to mode ties

Use [the four graph costs](rays.md) and the [boundary theorem](boundary.md). Introduce a quantity for any nonempty polytope $Y$. In its affine hull put

```math
 T(Y)=\min_{Q,A}\ \max_v s_A(v,-h_Y(v)),\qquad
 A(v,t)=\max(0,t+h_Y(v))+h_Q(v,t).
```

Here $Q$ is any polytope in the same space as the pyramid over $Y$. The finite homogeneous signed graph must be correct everywhere, including both open sides, although **only prices tying the two modes** are measured. The minimum is attained since this is a nonempty integer optimization. We do not define this minimum using approximate graphs directly on their tie surface. For bounded-error applications always take the exact homogeneous limit first, then transport strict signs on a ray.

Affine coordinate changes on $Y$ preserve $T$. Translations shear the offset linearly. Redundant coordinates can be removed by restricting to a linear section of the price map, which projects the addition, or inserted by pulling back a graph and its addition, with the same offset correction. Thus the same definition in a larger space gives the same value.

The following hold for arbitrary nonempty polytopes, with $C$ any one of $`S,G,S^+,G^+`$.

```math
\begin{aligned}
 \dim Y &\le T(Y)\le S(Y),\\[0pt]
 T(Y)=\dim Y &\iff G(Y)=\dim Y,\\[0pt]
 T(Y\times Z)&\ge T(Y)+T(Z),\\[0pt]
 C(J(P,Y))&\ge C(P)+1+T(Y).
\end{aligned}                                                       \qquad (8)
```

For the first line, on the relative interior of a facet of the losing cone $K$ the raw rank argument in [the first note](rays.md) gives $`\dim Y`$ simultaneous strict comparisons at a generic point. For the upper bound add one final comparison, always tied on the test surface, to an optimal strict graph for $Y$. The equivalence is [the boundary theorem](boundary.md). The product and join conclusions will follow from the next two arguments.

## Retain a face in a second comparison

At $`a=(v,-h_Y(v))`$ let $F$ be the entire maximizing face of $Y$. The derivative graph computes the pyramid support for $F$ plus the exposed summand. For any $w$, the direction $`(w,-h_F(w))`$ stays on the tie surface for sufficiently small positive steps. This follows from the exact expansion of $`h_Y`$ by the finitely many winners. The simultaneous strict identity of [the directional proof](rays.md#graph-model-and-the-common-input) therefore gives

```math
 s_A(a)+T(F)\le \max_v s_A(v,-h_Y(v)).                              \qquad (9)
```

One may restrict first to a price subspace coming from an affine image, shearing the offset for the translation. At a tie the residual budget is for the **full** preimage face inside the original polytope. For $`Y\times Z`$ first use only $Y$ prices and the offset, then apply (9). The first charge is at least $T(Y)$, and one can perturb on the tie surface to expose a unique vertex of $Y$ without losing any strict signs. The full preimage is a copy of $Z$. This proves superadditivity in (8).

For $J(P,Y)$ first set the $P$ prices to zero, select a boundary price with at least $T(Y)$ strict comparisons and again take a unique winner in $Y$. The exposed face is a pyramid over $P$. Directional restriction and the codimension bound (2)–(3) of [the first note](rays.md) give the final line of (8). In particular the extra one is paid after the boundary charge, even at the positive optimum. Swapping modes gives the other order.

## A weighted bound with a one-sided comparison

Let $X$ be an affine image of $Y$, written in full dimension $p$. For distinct nonempty $q$-faces $F$ of $X$ in any nonempty list, write $`Y_F`$ for their preimages in $Y$. Set $b=T(Y)$ and $`L=\min_F T(Y_F)`$. Then

```math
 \sum_F 2^{T(Y_F)}
 \lt 2^{b+1}\binom{b-L+q}{q}.
 \qquad
 \#\{F\}\le 2^{b-L}\quad\text{if }q=0.                              \qquad (10)
```

In particular $`T(Y)\ge\lceil\log_2|\mathrm{vert}(Y)|\rceil`$. The factor two in the general estimate is outside the binomial. A plain count of positions of all independent ties would have used $q+1$ in place of $q$ there.

**Records.** Take one graph attaining $b$ and restrict it to the $p+1$ projected prices including the offset. Write $`K_X`$ for the losing cone of $X$. For each $F$, take one price exposing precisely $F$ and tying the offset. Choose it generic in the $(p-q)$-dimensional subspace annihilating all $(x,1)$ with $`x\in F`$. In other words, avoid the kernels of all substituted linear comparisons nonzero on this subspace, over all finitely many sign choices. Exposing $F$ with the offset tied is relatively open in the subspace. At this price the number $`s_F`$ of strict tests satisfies $`s_F+T(Y_F)\le b`$ by (9).

Read the graph in order. At ties substitute a fixed one of the equal wires. Maintain the linear subspace $V$ cut out by the ties, initially all projected prices. When a comparison vanishes identically on $V$ skip it as a forced tie. Encode every other tie and intersect $V$ with its kernel. Record each strict sign as one binary choice. Each completed record has exactly $q+1$ encoded ties.

Indeed genericity keeps the chosen $(p-q)$-space inside $V$. At the end, the sign record holds on a relatively open convex subset of $V$. The graph is linear there, so the target face of the pyramid is constant. A maximizing linear form at any point must agree on that entire subset by nonnegativity of its affine slack. For an addition apply this to all pairs of maximizing vertices, then take first components. Thus all nearby prices still tie zero with $F$, giving the opposite dimension bound. This reasoning also separates records for distinct $F$.

**First contact.** Initially $V$ meets the interior of $`K_X`$. At the end $V$ is contained in a supporting hyperplane of $`K_X`$. At the first encoded tie where this interior intersection is lost, the current linear test has just one possible strict sign among all samples reaching this node. Otherwise its kernel would meet the interior inside the preceding $V$, by relative openness, density and convexity. In detail the interior in that subspace is dense in $`K_X\cap V`$ by mixing with a point of $V$ strictly inside $`K_X`$. This step works even when earlier ties had no supporting interpretation. Thus some tie removes **one strict branch** wherever it can first lose the interior.

**Counting.** Divide all leaf weights by $`2^L`$. The initial sign allowance is $n=b-L$. At any later node with $n'$ signs still available, the normalized weight of each leaf below it is at most $`2^{n'}`$ by (9). Define

```math
 U(n',a)=2^{n'}\binom{n'+a}{a}.
```

* After losing the interior, with $a$ encoded ties remaining, the subtree weight is at most $U(n',a)$. A strict branch reduces $n'$ by one and the tie branch reduces $a$ by one. Pascal's identity gives $U(n',a)=2U(n'-1,a)+U(n',a-1)$ for positive indices. When $a=0$ use the binary bound, and when $n'=0$ at most one path remains.
* Before losing the interior, with $a+1$ ties remaining, the weight is **strictly below** $2U(n',a)$. At ordinary splits use the same recurrence with $a$ counting the ties beyond the obligatory one. If $a=0$ no ordinary tie is possible. At a comparison whose tie loses the interior, one strict child has weight below $2U(n'-1,a)$ and the tie child at most $U(n',a)$. The sum is strictly below $2U(n',a)$ by $`2U(n'-1,a)\le U(n',a)`$. At zero signs there is at most one path of normalized weight at most one.
* For vertices count leaves without weights. A tie losing the interior now identifies a single vertex, since its nonzero equation spans the one-dimensional annihilator of that vertex's tie-price hyperplane. Equivalently its kernel is that facet plane. At an ordinary split there are at most two strict children. With $`n'\ge1`$ the bound is thus $`\max(2\cdot 2^{n'-1},1+2^{n'-1})=2^{n'}`$, starting at one for $n'=0$.

This proves (10). [Packing.lean](Packing.lean) verifies all three abstract tree inductions. The construction of the trees from the graph is a hand proof. The comparison tree serves only to count records of a **single graph**. Every lower bound on strict work is witnessed on one price.

## Sharp examples far above dimension

Take a star with $m-1$ edges and the empty matching, $`m\ge2`$. Price edge $i$ by $`ia+i^2 b`$ for $`1\le i\lt m`$. Its image $`Y_m`$ is the hull of $`(i,i^2)`$ for $`0\le i\lt m`$. Each vertex is uniquely exposed by $(2i,-1)$. Hence

```math
 T(Y_m)=S(Y_m)=G(Y_m)=S^+(Y_m)=G^+(Y_m)=\lceil\log_2 m\rceil .
```

The lower bound for $T$ is (10). For $`S^+`$, every full-dimensional generic comparison record fixes the winning vertex even under addition. Skipping identically forced ties on open branches gives a binary tree of depth at most the worst strict count. All vertices occur on these branches by density. For attainment use the [earlier parabolic reflection](../full-reading/projection.md#a-square-with-a-star-at-one-vertex), with the ordinary geometric precedent [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Write $`H_m=h_{Y_m}`$, $c=m-1$ and $`z=(a+cb)_+`$. Then

```math
 H_1=0,\qquad H_m(a,b)=cz+H_{\lceil m/2\rceil}(a-2z,b).
```

Pair label $i$ with $c-i$ for $`0\le i\lt\lceil m/2\rceil`$. The difference in favor of the reflected label is $(c-2i)(a+cb)$. Keep both labels at equality and count the middle label once. The fold needs one maximum per level. Its signed integer coefficients have $`O(\log m)`$ bits. As $c$ decreases geometrically, the successive first prices have magnitude $`O(m2^b)`$ and accumulated offsets $`O(m^2 2^b)`$ for inputs of at most $b$ bits, here using $b$ for bit length.

Consequently the ordinary join inequalities are sharp for an arbitrary first mode and a product of these stars and the factors in (6) in the second. For products of those kinds on **both** sides all four minima equal the sum of the individual costs plus one, by (8) and strict additivity for independent blocks. To apply the bound on both sides, first remove the second product to a pyramid, then expose the first mode by codimension one and use [strict additivity on independent products](../full-reading/strict.md#arbitrary-additions-faces-and-dimensions). The star contribution can grow without bound in fixed price dimension. The explicit star still has $m-1$ edges. If the products have $k$ square factors and star sizes $`m_i`$ in total, the direct graph has $`O(1+k+\sum_i\lceil\log_2 m_i\rceil)`$ wires and operations, maximum depth at most one plus the largest individual maximum depth, and adds logarithmically many bits in the number of factors for the final sums. It requires no choice of a unique winner.
