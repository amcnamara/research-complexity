# What the new high bits can compute

Say that one bit has arity at most $r$ **in the sum** if it is a threshold of a finite nonnegative weighted sum of increasing Boolean functions on at most $r$ inputs each. The whole bit can depend on every input. A constant term may instead be shifted into the real quota. We allow ties to pass. The following are comparisons of functions computed by **one bit**, with arbitrary redesign of that bit. Recombination of many bits is a different question.

## Increasing quadratic scores

A real multilinear score on the Boolean cube

```math
P(x)=a_0+\sum_i a_i x_i+\sum_{i\lt j} b_{ij}x_ix_j
```

is increasing exactly when, with symmetric indexing,

```math
c_i=a_i-\sum_{j\ne i} b_{ij}^-\ge0\quad\text{for all }i,
\qquad b^-=\max(-b,0),\quad b^+=\max(b,0).
\qquad (1)
```

In fact the least increment on inserting $i$ is obtained by setting exactly its negative neighbors to one. Since $`x_i\lor x_j=x_i+x_j-x_ix_j`$ on bits,

```math
P(x)-a_0=\sum_i c_i x_i+
\sum_{i\lt j}\left(b_{ij}^+(x_i\land x_j)+b_{ij}^-(x_i\lor x_j)\right).
\qquad (2)
```

Conversely the only nonconstant increasing Boolean functions of at most two bits are projections, AND and OR. Thus (2) gives equality of the score classes up to constants and equality of the threshold classes. Repeated variables cause no issue since $`x_i^2=x_i`$.

This decomposition is known. After subtracting the minimum and scaling a nonconstant score to maximum one it is the Boolean case of [Grabisch and Labreuche, v1, 22 January 2016, Theorem 2](https://arxiv.org/pdf/1601.05978v1#page=10). A nonnegative increasing real local term splits into indicators of its positive levels weighted by successive increments. See also the [explicit capacity basis at IJCAI 2019, p. 4 of the PDF](https://ijcai.org/proceedings/2019/0280.pdf#page=4). Equation (1) gives a direct check without a normalization premise.

## Strict extension over all fixed nonnegative degrees

Use $d\ge2$ disjoint pairs and require at least one point of **every** pair. This is a sum of $d$ binary ORs at quota $d$. Its minimum degree as a threshold of a polynomial with nonnegative nonconstant coefficients is **exactly** $d$. Here and below bits outside the displayed variables can be set to zero.

Choose a winner $W$ by taking one independent uniform point per pair. Choose a loser $N$ by omitting one uniform pair and taking every other point. For any squarefree monomial of degree $`1\le j\lt d`$, if it contains a pair it vanishes on $W$. Otherwise

```math
\Pr[e\subseteq W]=2^{-j}\le\frac1{j+1}\le1-\frac jd=\Pr[e\subseteq N].
\qquad (3)
```

The second inequality uses $`d\ge j+1`$. Constants agree. Thus the expectation of any proposed lower-degree nonnegative score is at most as large on winners as on losers, impossible for a separating threshold even with ties. The product of the $d$ pair sums at quota one attains degree $d$. This proves strict expansion beyond [the preceding fixed-degree comparison](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/comparison.md), even with real weights of unlimited precision. The function itself costs just $`2d-1`$ binary gates.

## Arity also matters

For $d\ge2$ take $d$ disjoint blocks of $d$ points each and again require a hit in every block. Its minimum arity in the sum is **exactly** $d$. The upper bound uses the $d$ block ORs. Define $W,N$ as above with pairs replaced by blocks. For a nonzero increasing local test $f$ on at most $`d-1`$ positions, call a block critical if omitting just that block from the full word makes $f$ false. If there are $q$ such blocks then

```math
\Pr[f(N)=1]=1-q/d,\qquad
\Pr[f(W)=1]\le 1-q/d .
\qquad (4)
```

Indeed for $`q=0`$ this is immediate. Otherwise each critical block contains at least one tested bit and any accepting input needs a tested one in each of them, by monotonicity. Even the first critical block has at most $`(d-1)-(q-1)=d-q`$ tested positions. The probability to choose one there is at most $`(d-q)/d`$. This proves (4), and the zero function also satisfies the comparison. Sum the inequalities with any nonnegative weights to rule out arity below $d$. Growing $d$ gives positive bits outside the entire fixed-arity hypothesis with just $`d^2-1`$ gates.

## Monotonicity after thresholding

Already at $`d=3`$ in (4), let $`t_i`$ count the ones in block $i$. Then

```math
\left[\sum_{i=1}^3 t_i(4-t_i)\ge9\right]
=\bigwedge_{i=1}^3 [t_i\ge1].
\qquad (5)
```

A block contributes $`0,3,4,3`$ at counts $`0,1,2,3`$. A missing block gives at most eight overall. Three nonempty blocks give at least nine. Expansion on bits gives singleton coefficients three and within-block pair coefficients $-2$. The final answer is increasing although this score decreases on the last insertion in a block. More strongly, by (1)–(4) **no** globally increasing quadratic score represents that answer at any quota. This bit belongs to the new comparison through arity three. The example leaves open whether every increasing answer with a signed quadratic threshold representation has some fixed arity bound in the sum, uniform over lengths.

## Exact checks

Run `python3 -B` on [classes.py](classes.py). For six binary blocks it checks all monomials through degree six. Domination first fails on the 64 degree-six transversals. On the nine-bit instance it checks all six increasing tests on every pair, including projections and constants, and all 512 values in (5). The 169 losses have maximum eight and the 343 wins have minimum nine. It also checks (1) and (2) for all 15,625 triples of linear and triples of pair coefficients in $`\{-2,-1,0,1,2\}`$ on three bits. Exactly 1,171 scores are increasing.
