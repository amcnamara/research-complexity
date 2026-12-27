# Random orders and the cost of choosing an order for a column

Use the [greedy system](../bt-even/forest.md) on all graphs with even $`n\ge6`$, $`N=\binom n2`$, and $`L=\lfloor\log_2 n\rfloor`$. For a rejected graph $y$ and a fractional input $z$, write

```math
a=\sum_{e\in y}(1-z_e),\qquad b=\sum_{f\notin y}z_f.
```

The ordinary distance is $a+b$. An order determines a greedy spanning forest $`F_y`$. The inequalities below use only the polynomial system. The [common input obstruction](orders.md) also works under additional constraints.

## One fixed added edge has logarithmic expected load

Fix **any distribution** on edge orders before seeing $y$. For each order $\pi$ and $y$ allow arbitrary nonnegative [individual prices](../bt-even/prices.md), paying each $`e\in F_y`$ separately for every accepted graph $x$,

```math
[e\in x\setminus F_x]\le\sum_{f\in x\setminus y}c_\pi(e,f;y).
```

Extra terms from $`y\setminus x`$ are harmless in the test. The load on $`f\notin y`$ is $`C_\pi(f;y)=\sum_{e\in F_y}c_\pi(e,f;y)`$. There is a **single** $y$ and a **single** absent edge $f$, both independent of the sampled order, with

```math
\mathbb E_\pi C_\pi(f;y)\ \ge
\frac1m\sum_{j=1}^{(m-1)/2}\frac{m-2j+1}{2j+1}
=\Omega(\log n),\qquad m=n-3.
```

This is sharp up to constants by the smaller-side prices of load at most $2L$ in every order.

Take a path on $`v_1,\ldots,v_m`$ and a disjoint triangle with distinguished vertex $w$. This is $y$, with two odd components. Write $`f_i=wv_i`$. The path edges $`e_i=v_iv_{i+1}`$ all belong to $`F_y`$. For $`1\le j\le i\le m-j`$ set

```math
x=y\cup\{f_{i-j+1},f_{i+j}\}.
```

It is connected and accepted. If $`e_i`$ is last on the cycle of length $`2j+1`$ formed by the two spokes and their intervening subpath, then the earlier alternative path skips $`e_i`$ in $x$. The two prices for that edge must sum to at least one. For fixed $i$ distinct radii $j$ use disjoint pairs of spokes. Summing these tests shows that the load over all $m$ spokes is at least the number of successful pairs $`(i,j)`$.

Label the template by a uniformly random bijection onto the vertices of the complete graph. For **each fixed order**, rotations of the cycle permute all its edge roles transitively while preserving its edge set. Thus the success probability is $`1/(2j+1)`$, without independent edge ranks. Linearity and averaging over the order law give the displayed bound, by fixing one labeling and spoke. Already the radii up to $`m/4`$ give the growth rate. This uses the two-spoke idea from the supervisor's [fixed-order test](../bt-even/prices.md), with a common labeled path in place of a tree scheduled for one order.

The fixed spoke can carry a unit test weight independently of the sampled order. This measures prices. The test does not assert feasibility of that weight as a bad fractional input, or a lower bound against joint accounting.

## A fixed input for almost every sampled order

For a direct statement with fractional witnesses, take $T$ even and $k$ as in [the branch construction](orders.md), writing $B_0$ for its private branch size. Assume $`2+2TB_0\le n`$. For each order the chance over labelings that some side has too few good branches is at most $`2^{1-T}`$. Averaging first over the chosen law of orders fixes a single labeling, reject and input for which orders of total probability at least $`1-2^{1-T}`$ have the stated witnesses. Their ordinary loss is $`(8-4/2^k)/k`$. For example take $T$ of order $`\sqrt n`$ and let $k$ grow as in the size estimate with $`n/T`$ in place of $D$. This estimate allows an exceptional set of orders. The finite-list result excludes exceptions by a union bound.

## Paying for column dependence

For any order and any feasible witness the [forest parity argument](../bt-even/forest.md#charging-the-skipped-edges) gives

```math
1\le a+b+\sum_{e\in F_y}(z_e-h_e).
```

For a given $y$ put a spanning forest $`A\subseteq y`$ of $y$ first. This gives $`F_y=A`$, and no edge in $A$ can be bypassed. The inequality gives unit margin. To make this work simultaneously with common row witnesses, include an order for every labeled forest, using any fixed tie breaking. There are at most $`n^n`$ forests, encoding each by its parent map with the least vertex of each component a self-parent. This uses $`O(n^n N^2)`$ inequalities. A single order chosen freely for each column would omit this cost.

### A shorter list for fixed margins below one

For each fixed $`0\lt t\lt 1`$ there exists a preselected list of $`\exp(O_t(n\log\log n))`$ orders giving ordinary margin at least $t$. This positive control still leaves a gap to the [necessary exponential list size](orders.md).

Put $`p=\min\{1,t^{-1}-1\}/(8L)`$. Choose $s$ independent random edge sets, each including every edge independently with probability $p$, where

```math
s=\left\lceil32(N+1)p^{-n}\right\rceil .
```

Give each set $H$ an order placing $H$ first. We can fix the list so that every forest $A$ is contained in at least one such $H$ and among the sets containing $A$ each $`f\notin A`$ occurs in a fraction at most $4p$. Indeed the hit counts $X$ for $A$ and $Y$ for $`A\cup\{f\}`$ have means $`u=sp^{|A|}`$ and $pu$, respectively. Markov's inequality on $`2^{-X}`$ and $`2^Y`$, using independence across sets, gives

```math
\Pr[X\lt u/2]\le e^{-(1-\log 2)u/2}\le e^{-u/8},\qquad
\Pr[Y\gt 2pu]\le e^{-(2\log 2-1)pu}\le e^{-pu/3}.
```

Here logarithms are natural. Since $`|A|\le n-1`$, we have $`pu\ge32(N+1)`$. A union bound over at most $`(N+1)2^N`$ events suffices. Counts include multiplicities.

Now choose a spanning forest $A$ of the rejecting graph. Whenever $`A\subseteq H`$, the entire greedy forest $`F_y`$ is in $H$, even if different from $A$. Each of its skipped amounts can use only earlier edges of $H$. The smaller-side argument therefore gives

```math
1\le a+b+2L\sum_{f\in H\setminus y}z_f.
```

Average over exactly the sets containing $A$. The forest witnesses may differ, while the same $z$ occurs in each summand. Since $`f\notin y`$ implies $`f\notin A`$, this gives

```math
1\le a+(1+8Lp)b\le (a+b)/t .
```

The list costs at most $`2N+s(10N+2nN+n^2+5\binom N2)`$ inequalities with free equations, and each accepted row can lift to the entire list independently of $y$. Only the proof's averaging weights depend on the column. This explains why the lower bound for a single fixed distribution of prices is compatible with the upper control.
