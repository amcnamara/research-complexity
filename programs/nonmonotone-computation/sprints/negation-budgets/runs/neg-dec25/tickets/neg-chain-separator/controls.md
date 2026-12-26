# Controls and changes to the library

Use [the same guard, address checks, data table and ordered cofactors](source.md).

## A source that uses the row gates directly

Take $H$ to be an AND of ORs over a partition of the rows into $`\sqrt n`$ groups of $`\sqrt n`$ rows. Its source meets the same end tests, including two decisive consumers. Use all the unmodified lookup outputs $`z_i`$ from the frozen branches as inputs. Above those gates the group ORs and final AND need two unbounded levels or $`n-1`$ binary gates. Evaluate (2) by two more binary gates and at most five for $`\Phi`$, taking $`U,L,P,J,R_0`$ directly from the library. This is a positive separator and the complete answer. The library itself costs at most two copies of the linear-size source. The guard stays a complete alternating tree throughout.

## When rewiring raw inputs suffices

For **any** choice of $H$ in this particular construction, three projected signals suffice in addition to the unaltered shallow gates. Grant the option to substitute a raw coordinate for another, duplicating coordinates as necessary. Only the $n$ guard ports of $W$ need to move in each request.

* Take the actual gate $`H(a)`$ with $`w_i`$ replaced by $`Y_i^1`$. Denote its value by $`a_Y`$.
* Take $`H(b')`$ with $`w_i`$ replaced by $`X_i^1`$. Denote it by $`b_X`$.
* Take $`W^*`$ on the zero rails $`X_i^0`$, giving $`c_X`$. Even without duals, the OR immediately above $W$ begins with the alternating pattern of $`W^*`$. Retain the first $2k$ levels of that OR-rooted tree and substitute the corresponding zero rail in both positions of each remaining bottom OR, so each becomes a single input.

Use the new output

```math
\Phi\left(U\lor\big(L\land(a_Y\lor(c_X\land b_X))\big)\right). \qquad (5)
```

Only $`U=0,L=1`$ matters inside the outer expression. This implies validity and $`X\subseteq w\subseteq Y`$. Both projected branch inputs still satisfy their interval conditions, so $`a_Y=W(Y)\land H(z)`$ and $`b_X=W(X)\lor H(z)`$. Since $`c_X=\neg W(X)`$, if $`W(X)=0`$ the second term supplies $`H(z)`$, and if $`W(X)=1`$ then $`W(Y)=1`$ and the first term supplies it. This proves (5) on the whole cube. No monotonicity of a partially selected conjunction is assumed.

Pay for three new copies of at most the source size, two frozen copies and at most nine additional binary gates for (5). The variant without duals can use up to $2n$ coordinate substitutions in the last request. This repair is specific to the direct address representation. Its endpoint masks were exposed as raw rails.

## How few changes can work?

Suppose a bottom signal can substitute at most $b$ other raw coordinates in addition to arbitrary pins and the dual option. Treat those $b$ positions as formal positive arguments to $g$. With $y$ their actual values, use the identity

```math
g(y)=\bigvee_{I\subseteq[b]}
  \left(g(\mathbf1_I)\land\bigwedge_{i\in I}y_i\right).
```

Here the remaining arguments are untouched. Every passing term implies the output by monotonicity, and the term for the exact support of $y$ suffices. The new occurrences use at most $`2^b`$ pinned signals and $`O((b+1)2^b)`$ binary gates per request. Applied to an unbounded fan-in assembly of size $S$ and depth $d$, first unfold the assembly and then make this substitution **only at its leaves**. By [the formula lower bound](depth.md) one needs

```math
(d+1)\log(2+S)+b=\Omega(p\log N).
```

Thus for polynomial size and fixed depth some request has to move $`\Omega(p\log N)`$ coordinates. The same proof works for a fixed pointwise advantage with per-draw caps. If the new arguments are positive formulas, add the log of their maximum leaf count to the left side. For a nested system the expansion must instead be paid at every affected level.
