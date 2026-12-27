# Adaptive queries to sparse sets

**Density · candidate hand proof.** This composition argument uses the [one-sided density bound](fiber.md) (3) under the same uniform list law. It handles rejection and arbitrary final decision rules. In particular it covers a reduction that accepts when *none* of its sparse queries succeed.

## Resource inequality

Fix the input-independent random seed. At any node determined by the seed and previous answers, allow one of the following actions.

* Ask a single affine parity directly. Charge one.
* Ask whether a finite binary string $`F(X)`$ belongs to a fixed set $Y$ of at most $K$ strings. Each bit of $F$ has its own affine parity decision tree of depth at most $r$. An empty target or a depth-zero query costs zero here.
* Stop with a bit determined by the transcript and seed.

For a membership query with $`K,r\ge1`$ charge

```math
B(r,K)=(2^{r+1}-2)\log_2(2K).
```

Use finite trees, with arbitrary variation of $`F,Y,r,K`$ by node. Reusing the same input, correlated answers and shared random coins are allowed. The charges bound the number of affine observations sufficient for an auxiliary partition in expectation. They say nothing about the cost to implement or find that partition. In particular no efficient access to $Y$ or to its enumeration is required.

Let $L$ be the sum of charges on the actual transcript. In the notation of [the image bound](fiber.md), the distributional inequality is

```math
m(1-p)\lvert a-b\rvert\le \mathbb E L .\qquad (4)
```

It also bounds the total variation distance between the two conditional laws of the entire transcript, including the seed, by $`\mathbb E L/(m(1-p))`$. Every event of that transcript can be used as the final bit with unchanged cost.

## Both answers in one partition

Consider a single sparse query on any nonempty affine starting cell $C$, with the uniform law on that cell. Put $`c=|Y\cap F(C)|`$ and $`V(c)=\log_2\max(1,2c)`$. We can refine $C$ into affine subcells deciding membership, at expected additional codimension at most $`(2^{r+1}-2)V(c)`$.

Proceed by induction on dimension. If the answer is constant, stop. Otherwise $`c\ge1`$ and some output bit varies on $C$. Pick a majority value of this bit among the $c$ distinct reachable target strings, breaking ties arbitrarily. Because the bit varies, some point has the opposite value. Its path forces this opposite value on a subcell of relative codimension $`1\le d\le r`$. Test independent equations defining that subcell up to the first mismatch, exactly as for (2), this time **keeping** the branch that satisfies all $d$ equations.

No branch can gain reachable target strings. The full match, of probability $`2^{-d}`$, leaves at most $`\lfloor c/2\rfloor`$ of them. Thus the potential drops by at least one on that branch, including when $`c=1`$. The expected increase in codimension at this split is

```math
\sum_{i=0}^{d-1}2^{-i}=2(1-2^{-d})\le (2^{r+1}-2)2^{-d}.
```

Each child has smaller dimension and is uniform conditional on reaching it. Adding the induction costs gives at most

```math
(2^{r+1}-2)\bigl(2^{-d}+V(c)-2^{-d}\bigr).
```

This proves the assertion. A test for a single known target alone does not account for arbitrary unions of accepting fibers or the cost of continuing after rejection. The majority choice is what avoids paying linearly in $K$.

## Compose under the original law

Refine every current affine cell by the partition for the next query or by the next direct parity. The transcript is constant within each current cell, so the parameters are already fixed there. Although a transcript by itself may have a nonuniform mixture of affine cells, the conditional law within each refined cell is uniform. The refinement introduces no observations into the original transcript. Summing the conditional bounds over reached cells, queries and coins gives $`\mathbb E J\le\mathbb E L`$ for terminal codimension $J$. Finite trees with unbounded lengths over different seeds are allowed by averaging the nonnegative charges.

By (3) on terminal cells returning one,

```math
p a\le p u+(p/m)\mathbb E[J\mathbf 1_A],
\qquad (1-p)(a-b)=a-u\le\mathbb E J/m.
```

Use the complement decision for the other sign. This proves (4).

## Transfer and boundary

For at most $q$ sparse queries in expectation to the exact $`n^2`$ De Morgan slice with $`2^n\le N^{O(1)}`$, uniform depth bound $r$ per table bit and $h$ direct affine parities in expectation, (4) gives

```math
m(1-p)\lvert 1-\alpha-\beta\rvert
\le h+O\bigl(q\,2^r w^2\log(w+2)\bigr).
```

The constant depends on the common polynomial length bound. In particular, if the right side is $`o(m)`$, even the best final use of the transcript has vanishing conditional advantage. This includes polynomially many queries in $w$ at $`r\le w/2`$ and $`h=o(m)`$. The charge uses all reachable target strings in each mixed cell. For example, take the identity map at depth one, query membership in $`D^c`$ and negate the answer. The query has zero target images on distinct lists, yet the final decision is exact. The target here is dense. This example rules out counting only target images from correctly accepted source lists in (4).

There is a simple control with more direct observations. Read all $2wm$ input bits as direct parities and decide distinctness from the transcript. This has unit advantage. A controller with free access to the source decision could achieve the same by making zero queries, violating (4) if that extra access went uncharged. The bound does not address general preprocessing, or an ordinary gate lower bound for the target.
