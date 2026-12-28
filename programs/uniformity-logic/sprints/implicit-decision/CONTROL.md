# How coarse can the count estimates be?

[Brief](SPRINT.md) · [Full prefix criterion](../exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md) · [Mass calculation](../exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md) · [Finite checks](control.py)

This working calculation isolates the accuracy needed from a counting algorithm. It supplies no estimator and has no independent verdict or priority claim.

## A deterministic test with fewer output positions

Let $D$ be the exact positive-size bit, $D(0)=0$, and $F(t)=\sum_{u=1}^tD(u)$. Put $X=2^h$ and take as premise $F(X-1)=O(X^\rho)$ for the literal unary table grammar, with $\rho=1/(4d)$ as in the prior calculation. This is a bound on the number of successful **sizes**. Multiplicity of histories or labelled graphs cannot replace it.

Fix any rational $`0\lt\eta\lt1`$ and put $q=2^{\lfloor\eta h\rfloor}$ and $b=X/q$. Estimate only the $q$ block starts $F(ib)$ for $0\le i\lt q$. Suppose a deterministic polynomial-time algorithm on $1^X$ produces integers $a_i$ with

```math
  \frac{1}{q}\sum_{i=0}^{q-1}|a_i-F(ib)|=O(X^{\rho-\epsilon})
```

for some fixed $\epsilon\gt0$ at every sufficiently large horizon. Repeat $a_i$ on its block, clipping it first to $[0,X]$. Clipping cannot increase the error at the start. Monotonicity gives

```math
 \frac1X\sum_{i=0}^{q-1}\sum_{u=0}^{b-1}|a_i-F(ib+u)|
 \le \frac1q\sum_i|a_i-F(ib)|+
 \frac{b-1}{X}\sum_i\big(F(ib+b-1)-F(ib)\big).
```

Here the left side can use the clipped entries and the right side the original ones. Each inside-block increment appears in at most $b-1$ later positions. The differences use disjoint intervals, so the penalty is at most $F(X-1)/q$. The resulting saving is $\min(\epsilon,\eta)$. Writing the full batch takes polynomial time, including copying at most $O(\log X)$ bits per entry after clipping. Apply the checked prefix criterion under its exact graph premise. Conversely a unary polynomial decider can sum the bits exactly at all starts with polynomial total cost.

Consequently even the choice $\eta=\rho/2$ suffices. For a fixed horizon the input still specifies the numerical length in unary. A polynomial bound in that length may hide expensive searches on short binary words, and all those costs must be counted. A smaller output list by itself yields no speedup.

## The error budget for differences

Suppose an algorithm estimates the block increments $F((i+1)b)-F(ib)$ for $i\lt q-1$ with errors $e_i$. Reconstruct starts from zero. The exact average error before clipping is

```math
  q^{-1}\sum_{i=0}^{q-1}\left|\sum_{r\lt i}e_r\right|.
```

With even $q$, errors alternating $+a,-a$ cost $a/2$ on average. With identical positive errors of the same magnitude the cost is $a(q-1)/2$. Give bounds on cumulative signed errors, including exceptional blocks. A claim about mean local error alone can lose the entire saving. The [existing truncation](../exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md) has a same-sign omitted tail. Test a correction on an immediately accepting machine before attributing any gain to cancellation.

## Why generic interpolation can fail

Even allowing exact adaptive queries, a deterministic interpolator relying only on monotonicity, binary increments and total mass cannot generally use $X^{o(1)}$ queries for a fixed power improvement. Fix $M=\lfloor X^\rho\rfloor$ with $0\lt\rho\lt1$. **For adaptive queries a single hidden cluster would be easy to locate by bisection.** Instead, for a budget $q=X^{o(1)}\ge1$ partition positions $1,\dots,X-1$ into $2q$ consecutive blocks of lengths differing by at most one. In each block prescribe $a=\lfloor M/(2q)\rfloor$ increments. They may be packed at its beginning or end. For large $X$, each length $l$ satisfies $l\ge2a$ and $a\ge1$.

Run the algorithm against all-early packing. Change every unqueried block to late packing. At least $q$ blocks change. All queried answers agree because the mass of each block is fixed. Determinism preserves the transcript even for adaptive queries. The sum of absolute differences between the two prefix arrays inside each changed block is $a(l-a)$. Thus one of the two mean errors is at least $qa(\min l-a)/(2X)=\Omega(X^\rho/q)$. Both arrays start at zero and have the same total at most $M$. The argument allows the algorithm to know the partition and mass.

This counterexample concerns a generic query model. Its arrays need not arise from the fixed machine grammar, from permitted square positions or from any graph. An actual size decider is free to inspect and exploit the grammar. The research question is whether that structure allows estimates at enough block starts, with sufficient accuracy and one common running-time exponent.
