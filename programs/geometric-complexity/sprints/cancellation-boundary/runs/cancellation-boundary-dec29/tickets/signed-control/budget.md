# How much can a common summand change the price?

On the two-port control the worst possible increase from adding a polytope with at most $d$ inequalities is between $d-o(d)$ and $d-1$ in the range below. This holds **on both terms at once**. A projection of a simple bipartite perfect matching polytope realizes the lower example with only one occurrence of each varying price. Thus even paying for every inequality of the added polytope can leave almost one independent measurement per inequality.

Use the [measurement model and counting inequality](menus.md#model-and-count) at `b809fff95df6a8096663837e8de0dbd3526853a3`. Write $`\rho(f)`$ for the minimum maximal measurement rank $h$ computing $f$ exactly on the price box with fixed bounds $L$ on alternatives and $n$ on graph order. The bounds are upper limits. Free offsets include affine terms and upper semicontinuous functions of the same linear measurements as the edges. This result depends on the [supervisor's contact argument](../../reports/2026-12-29-190616-shared-prices.md) at `6398d231dad91e6669246507f8e01151770ee2cc` through that inequality. It measures representations of individual supports, with no claim on a minimum over their differences.

## Upper bound for arbitrary additions

Let $`G(p)=h_S(c+Ap)`$ for a polytope $S$. Write $u$ for the affine dimension of the slopes $`A^\top v`$ of vertices of $S$ that are optimal somewhere on the box. Then

```math
|\rho(f+G)-\rho(f)|\le u\le\dim(A^\top S).
```

Indeed $G$ is affine plus a continuous maximum of affine forms in just $u$ independent measurements, by taking differences from one such slope. Adjoin those measurements to each graph's linear map and add this function to its offset. Subtracting it works too, because adding a continuous function of either sign preserves upper semicontinuity. This keeps the graph and alternative budgets fixed, including any sharing within a graph. In particular a sum of $s$ segments can change the price by at most $s$ even with exponentially many winners.

If $S$ has a lift with at most $d\ge1$ inequalities and arbitrary equations, then $`\dim(A^\top S)\le d-1`$. To recall the standard dimension bound, restrict to the affine hull of the lift and map to the vector of inequality slacks. The linear kernel consists of free two-sided directions, killed by the bounded projection. If projected dimension were $d$, the slack image of the affine hull would have to fill $`\mathbb R^d`$ and the induced projection would be injective there. Feasible slacks would fill the nonnegative orthant, contradicting boundedness of its projected image. This argument allows an unbounded lift. Compare the [slack rank discussion](https://arxiv.org/pdf/1505.08031#page=2).

## A family approaching the upper bound

Take $`4\mid m`$, $m$ tending to infinity, and the entire $`D=m(m-1)`$-coordinate box $`(-2,4)^D`$ of alternative exit prices on third rows. The center exit has price one. All other prices of the **two-port** family are fixed arbitrarily. Allow $`1\le L\le m^C`$ and $`16m^2\le n\le m^C`$ for a fixed $C$ admitting this range. The [private-leaf graph](menus.md#two-ways-to-pay-for-exactly-the-same-graph-choices) fits this budget, so the two supports of $`P_2+B`$ and $B$ each have rank cost zero. The cube alone has a constant score here.

Take any integer inequality budget $d$ with $`d/(\log m)^2\to\infty`$ and $d\le D$. Put

```math
\ell=\lceil\log_2(m+1)\rceil,\quad a=\max\left\{\lceil d/m\rceil,\left\lfloor\sqrt d/\ell\right\rfloor\right\},\quad k=\left\lfloor\sqrt{d/(a+2)}\right\rfloor,\quad b=k^2.
```

Use $b$ third rows in $k$ blocks of size $k$, with just $a$ alternative prices per row. Here $a\le m-1$, $b\le m$, $`a\to\infty`$, and $`k/\log m\to\infty`$. For the last limit, $d/(a+2)$ has order at least a constant times $`\min(m,\sqrt d\,\ell)`$ for large $m$. Hence $ba=d-o(d)$.

For each block form a pyramid. The apex contributes one to the center coordinate. The base is the product of $k$ simplexes choosing either zero or one of the $a$ unit alternative readings at each row. Sum the pyramids to get $S$, using the same center position. Equivalently for each block use an apex weight $\lambda$ and per-row entries $z$ with

```math
\lambda\ge0,\quad z_{ij}\ge0,\quad \sum_{j=1}^a z_{ij}\le 1-\lambda\quad\text{at each row}.
```

Indeed $`\lambda\le1`$ follows, and dividing the row vectors by $`1-\lambda`$ when positive gives a point of the base. Project by summing the apex weights and keeping the row coordinates. This uses $`b(a+1)+k\le d`$ inequalities. Nonzeros and arithmetic coefficients are linear in $d$ in number with constant bit length, plus indices taking $`O(\log m)`$ bits each and the ambient coordinate convention.

On the box the support per block is

```math
\max\left(1,\sum_{i\text{ in block}}\max(0,p_{i1},\ldots,p_{ia})\right).
```

For every nonempty word on $a+1$ symbols with $s$ named entries, set the named prices to $1/s$ and all other used prices to $-1$. Exactly one base word ties the apex. The projected difference is the word with a unit in each named position, and the local variable part is its positive-part hinge. Thus [the count (1)](menus.md#model-and-count) applies with alphabet size $a+1$ in place of $m$, $g=k$, and $n,L$ unchanged. The positive signs use positive anchor directions. Only the hinge patch and its disjoint supports enter that count. Freeze all other coordinates at zero, an affine restriction which cannot increase the measurement rank. The same bound holds with any further finite convex addition, including either original support.

In [estimate (2)](menus.md#scaling-and-gates), $`t=k-O(\log m)`$ and $`\lambda_{\rm count}=O(k\log m)`$ since all dimensions and graph budgets are polynomial in the ambient $m$. Thus each of the two supports after common addition has

```math
\rho\ \ge\ ba-O((a+1)k\log m)=d-o(d).
```

This estimate is conditional on the cited internal counting argument, without a claim of independent confirmation. It does not use a direct-product lower bound for extension complexity. Applying the first section shows why a substantially smaller lift of this particular summand cannot achieve the same increase. The estimate concerns $d$ inequalities, separately from the description length.

## A matching and a gate check

A single apex arc competes with a chain of $k$ steps between the same source and sink. At each step use $a+1$ two-arc choices through distinct private vertices. Charge the center input once on the apex arc and each selected input once on the first arc of its choice. The zero choices cost zero. Split every internal vertex into an input and output with an idle edge as in [the branch control](menus.md#a-cheap-addition-that-forces-the-same-price-at-two). There are $`J=k-1+k(a+1)`$ internal vertices before splitting and $2+2J$ vertices and $1+2k(a+1)+J$ edges after. Acyclicity and the forced unit path give a bijection. Over all blocks this is $O(d)$ simple bipartite size, with sparse descriptions of $`O(d\log m)`$ bits via nested loops. Every variable price appears on one edge. The center is reused. On integer inputs of bit length $w$, totals use $`w+O(\log m)`$ bits. Direct arithmetic uses $ba+k$ binary maxima and $b-1$ additions, including summing across blocks, for $`b(a+1)+k-1`$ gates. This upper bound is one less than the displayed inequality count.

Even though the summand is easy in all these models, its addition forces the increase in the restricted price measure. The original two-port scores, their maximizers and the difference of supports are unchanged after cancellation. An invertible coordinate change, including the XOR map with singles, preserves this conclusion under pullback of the box. BUILD and REUSE should distinguish the minimum cost after removing a common term from that of either given numerator or denominator.

[Python checks](pyramids.py) exhaust the matching multisets for $(a,k)=(1,2),(3,2),(3,3),(4,3),(7,2)$ and all corresponding nonempty words. Run `python3 -B pyramids.py` here. The script also checks the budget inequalities for each permitted $m$ through $100$ and each $1\le d\le D$. Its large-size examples are only integer evaluations of a weakening of (2), using binary lengths to bound natural logs above and $`e/(1-(a+1)^{-k})\le4`$ for $k\ge2$. No large graphs are constructed. There is no formal coverage of the limit or measurement argument. Priority for this use of the elementary pyramids remains open.
