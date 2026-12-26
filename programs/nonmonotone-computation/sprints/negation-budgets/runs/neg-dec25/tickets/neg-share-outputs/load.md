# How much cancellation can replace a shared output?

Use [the full signed model (1)](elimination.md) with **arbitrary** helpers, even free labels. For each used label $y$ define

```math
P_y=\max_{x:h(x)=y}\sum_{i:c_i\gt 0} c_i W_i(x) A_i(y).
```

These maxima charge positive contributions on **consistent inputs only**. Assume either support or total mass is polynomial, with fixed exponent $d$ so the chosen cost is at most $`n^d`$ eventually. For fixed $`0\le\epsilon\lt 1`$,

```math
\sum_y P_y=\Omega( (1-\epsilon)\log\log n ). \qquad (8)
```

For nonnegative coefficients each maximum is at most $`1+\epsilon`$. Thus at any fixed positive error below one, [the upper bit count (5)](scales.md) is sharp to additive $`O(1)`$ in that class. The same follows for any constant cap on absolute contributions per consistent input. In particular one bit fails there. For arbitrary signs and $a$ available codes, some input needs positive load $`\Omega((1-\epsilon)(\log\log n)/a)`$ and negative magnitude at least that much minus $`1+\epsilon`$. A bound on total coefficient mass by a polynomial alone **does not** provide a constant cap.

The [earlier harmonic argument](https://github.com/amcnamara/research-complexity/blob/4285daa839b75a816df7bb203cc578007ad0137e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures/result.md) treats one-hot success and tests attached to the three labels of a flag. Here a term can fix many unrelated comparisons. Instead of a unique flag, we charge a unit of fractional weight per input. Instead of the complete persistence of one chosen flag, we permit a bounded number of intervals that could destroy each chosen term. A random short prefix of the arrival permutation avoids those intervals with constant probability.

## Restrict all terms once

Let

```math
R=\lceil(\ln n)^3\rceil,\quad
L=\left\lfloor\frac{\ln n}{12\ln\ln n}\right\rfloor,\quad
s_0=0,\quad s_i=R^i\quad(1\le i\le L),\quad m=s_L .
```

Thus $`m=n^{1/4+o(1)}`$. Take a random leading pool of $m$ vertices above an independent ordered tail. As in [the matching estimate (5)](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md), a fixed cube survives and needs more than $k$ vertices to cover its internal edges with probability at most $`(8m/n)^{k+1}`$. Indeed a maximal matching of size $q$ has $`2q`$ endpoints covering the graph. If exactly a specified $b$ of those endpoints enter the pool the joint chance of this and survival is at most $`(m/n)^b2^{b-q}`$ by independent matched directions in the tail. Sum over $`b\ge k+1`$, extracting $`(8m/n)^{k+1}`$ and bounding the remaining sum by $`(25/32)^q`$.

Take an integer $`k\gt 2d+4`$. Fix one restriction where in the support case no such heavy term survives, or in the mass case their total absolute mass is $`o(1)`$, by the expectation bound $`n^d(8m/n)^{k+1}`$. Drop them. Fix for each remaining term a cover of at most $k$ vertices. Set $`\alpha=(1-\epsilon)/2`$. On every restricted tournament the remaining **positive** terms active at its actual code have sum at least $`\alpha`$ for large $n$. The full helper map can still be arbitrary after restriction. Fix a designated raw witness in each term.

## Random intervals and one unit of charge

Give the pool a uniform random order of its labels. Interval $i$ consists of positions $`s_{i-1}+1,\ldots,s_i`$. Sample a uniform tournament of independent fair edges on the entire pool separately from the order. For every nonempty $`I\subseteq [L]`$ let $`i=\min I`$ and form $`X_I`$ using the following ordered parts.

* The **entire prefix** of length $`s_i`$ is one part, using its sampled fair edges.
* Every other interval $`j\gt i`$ with $`j\in I`$ is a part using its sampled edges.
* Each remaining position past $`s_i`$ is a singleton.

All comparisons between parts point forward. This construction is coupled over $I$. The first part has a winner with probability $`s_i2^{1-s_i}=o(1)`$ uniformly. Without such a winner all contributing terms specify a triangle in a single active part. Give that part the index $i$ for the prefix and $j$ for a later interval.

On each board with no winner, distribute a unit among all retained positive terms active on its consistent code, in proportion to their coefficients. Write $w$ for a term's share, so $`w\le c/\alpha`$ for its coefficient $c$. Put zero shares on the exceptional winner boards. No arrival order is used to distribute the unit.

Fix $I$. With $`D=\lceil(d+3)\log_2 n\rceil`$, the expected total share on terms requiring more than $D$ comparisons **within the prefix** is $`o(1)`$. Conditional on the labels in the parts, each such term has raw probability at most $`2^{-D}`$ by independent fair edges. In the support case use a union bound. In the mass case sum $`c2^{-D}/\alpha`$ over terms. These bounds ignore the code condition, so it can depend on all the random choices visible in the board.

Expose the prefix label set and everything past it, and the sampled tournament, leaving the **order inside the prefix** unexposed. The board, code and shares are now fixed. For a term with at most $D$ prefix edges the chance that any endpoint of one of those edges lies in the first $`s_{i-1}`$ positions is at most $`2D/R`$. Discard shares with this defect or more than $D$ prefix edges. The expected remaining share is $`1-o(1)`$ uniformly over nonempty $I$. Here the endpoint bound multiplies just one unit of shares, even with unbounded coefficients.

When earlier intervals become active, all changed edges within the old prefix meet its first $`s_{i-1}`$ positions. Every retained share therefore keeps all its prefix requirements true. Its designated triangle if in the prefix belongs entirely to interval $i$. Beyond the prefix, changes occur only **inside newly active intervals**. For each retained term mark every inactive interval past the prefix that contains a cover vertex. There are at most $k$. If none of these is activated, all its other requirements stay true as well. This last assertion concerns raw comparisons. Its output tests will pass whenever the original code recurs.

## Counting arrivals

Independently choose a uniform permutation of the $L$ indices. For $`s=1,\ldots,b`$ with $`b=\lfloor L/(4k+4)\rfloor`$ let $`I_s`$ be its first $s$ indices. Count a retained share at step $s$ if its designated triangle is in the interval just arriving and its marked intervals avoid $`I_b`$.

Conditional on $`I_s`$ and the board data, the last index to arrive is uniform on $`I_s`$, independently of the remaining order. Thus the first test costs a factor $`1/s`$. The chance of any marked interval arriving by $b$ is at most $`k(b-s)/(L-s)\le1/2`$ by a union bound. The expected sum counted through step $b$ is at least

```math
(1-o(1))\frac12\sum_{s=1}^b\frac1s . \qquad (9)
```

For a fixed run of the permutation, group the counted shares by code. For each used code examine its **last occurrence through step** $b$. Every share counted under it is still active there by the preceding argument. A given term is counted at most once, since its fixed designated triangle occupies three fixed positions, all in the same interval whenever counted, and that interval arrives just once. Hence the sum of counted shares under $y$ is at most $`P_y/\alpha`$. This is a pointwise inequality. Taking expectations and using $`\ln b=\Theta(\ln\ln n)`$ proves (8).

No off-graph boundedness or separate low complexity of a helper was used. The proof relates small support or mass to cancellation. It does not preclude cancellation by other, newly true terms at a later occurrence of the code.
