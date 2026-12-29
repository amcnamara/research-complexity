# Quadratic logarithmic exponent with bounded clause occurrence

**Candidate refinement of [the halving bound](halving.md).** Suppose in addition that in the two conjunctions together, each bit occurs in at most $`\Delta\ge1`$ clauses. Then

```math
 \log_2(1+M_{\mathbb Z})=O\!\left(1+\left(h+\log(\Delta+1)\log(n+2)\right)\log(s+2)\right).
```

In particular the requested quadratic logarithmic exponent holds for constant occurrence, logarithmic width and polynomially many variables. Occurrence concerns the clause description of the **answer** after the first colour pins. Unary output locality does not bound this quantity. For example the [clock](overlap.md) may repeat a raw bit in arbitrarily many addresses. One may use any equivalent pair of conjunctions satisfying the occurrence hypothesis.

## A split with two probability bounds

At a stage with $r$ variables and positive maximum clause width $d$, set

```math
 d_0=\left\lceil\frac{\ln(32\Delta)}{\ln(155/144)}\right\rceil .
```

Use the sets of the original clause variables intersected with the current free set. This is independent of the values assigned on prior layers. For $`d\ge d_0`$ we will keep at most $`7d/8`$ variables of any clause. Independently retain each variable in $Y$ with probability $`3/5`$ before conditioning. Forbid the bad event that any particular clause retains more than $`7d/8`$ variables. Markov's inequality applied to two raised to the number retained bounds each event probability by

```math
 (8/5)^d2^{-7d/8}\le (9/10)^d .
```

Each event shares variables with at most $`d\Delta`$ others. For $`z=1/(32\Delta)`$, we have

```math
 (9/10)^d\le z(31/32)^d\le z(1-z)^{d\Delta}.
```

The second inequality follows from $`(1-z)^\Delta\ge1-\Delta z`$. We can condition on avoiding all bad events. Any event determined by $j$ coordinates then increases in probability by at most $`(1-z)^{-j\Delta}\le(32/31)^j`$. This is the conditional local lemma estimate in [Haeupler, Saha and Srinivasan, v5, Theorem 2.1](https://arxiv.org/pdf/1001.1231v5#page=6).

For completeness, condition on avoiding any set of other bad events. Induct on its cardinality to bound each bad event's conditional probability by $z$. Remove the neighbours of the event of interest from the conditioning. This leaves its original probability by independence. Restoring the neighbours divides the upper bound by at most one factor $`1-z`$ per neighbour, by exposing their avoidances successively using the induction hypothesis. This proves the conditional bound and positivity of all avoidance probabilities by the chain rule. The same argument for an arbitrary event on $j$ variables has at most $`j\Delta`$ neighbours. No algorithm for producing the conditioning is required.

In particular, after conditioning the probability that all $j$ specified bits are omitted is at most $`(64/155)^j\le2^{-j}`$. The probability that an individual bit remains is at most $`96/155`$. For smaller $d$, use ordinary fair independent retention without any width condition. Both probability bounds continue to hold.

## Iteration

As in [the active-child count](halving.md#the-size-of-a-nonzero-sum), sum over the $`(s+1)^{2d}`$ padded sequences. The first probability bound pays for all $`2^j`$ possible settings of the omitted bits. Thus the expected number bound is at most $`(s+1)^{2d}`$, simultaneously over all prior assignments. With positive probability this count is at most $`8(s+1)^{2d}`$ and $`|Y|\le 7r/8`$. Indeed the two failure probabilities add to at most $`1/8+(96/155)(8/7)\lt1`$. Choose such a split. An empty collection of remaining variables terminates the process. If there are only empty clauses and constants, the current alternating sum is at most one in magnitude.

There are $`O(\log(n+2))`$ stages. The sum of widths before falling below $`d_0`$ is at most $`8h`$ by geometric decay. The rest cost $`O(d_0\log(n+2))`$ in total width. Multiplying the active-child bounds controls each absolute mixed difference. Using $`V(f)\le(s+1)^{2h}`$ and [the signed reconstruction](faces.md) proves the estimate.

The occurrence restriction matters to this argument. With all $d$-subsets of a large set present as clause supports, keeping even $d$ variables retains a full clause. Any distribution always reducing that maximum must retain at most $`d-1`$ variables. If the set has more than $`2(d-1)`$ bits, some individual bit has omission probability above one half. This obstructs these two probability requirements together for that presentation. It implies no lower bound on signed mass.
