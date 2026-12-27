# Isolating the line obstruction inside the square

This is a secondary comparison prompted by the square proof. The [initial forecast](prediction.md) concerns the full grid. To test what makes it cheaper than the [one-anchor line](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/return.md), keep the word, anchor, orientation distances and number of available measurements the same in the following two restrictions. No change is made to the [error, timing, noise or budget](converse.md).

Keep every horizontal edge. Allow vertical edges along $k$ complete columns only. Number columns from zero. Set

```math
s=\max(3,\lceil L\rceil),\qquad k=2+\lfloor(B-4)/s\rfloor.
```

| Column choice | Indices | Leading coefficient |
|---|---|---|
| Spread | $0$ and $`2+js`$ for $`0\le j\le k-2`$ | $1$ |
| Packed | $`2j`$ for $`0\le j\le k-1`$ | $4$ |

Both graphs have $`(B+k)(B-1)`$ edges, the same degree counts and a shortest cycle of length six. Indeed, each contains columns zero and two, neither contains the final column and no two selected columns are adjacent. Horizontal degrees are fixed, and the same number of internal columns get the extra vertical neighbors. Distances from the anchor agree at **each** site, since one can go down the first column then along the row. The early-question proof by diagonals and shortest paths applies without change. The cycle rank also agrees because both graphs are connected. The comparison therefore tests the placement of the available checks.

## Spread columns

The checkerboard lower bound of [the converse](converse.md) applies. To attain its leading coefficient, use the strong and anchor margins $g,a$ from [the construction](construction.md). Get the anchor, top row and all selected vertical columns reliably. This determines the endpoints of every row segment between selected columns. From the last selected column to the right boundary there are at most $s$ edges per row. Read those strongly too. The number of scheduled strong edge votes is at most $`B+kB+sB`$ per grid.

For each intervening row segment below the top, vote on its at most $s$ edges with margin

```math
u=\left\lceil L/2+\log_3(16s)\right\rceil .
```

Check the XOR against the estimated endpoints. If it fails, replace the whole segment by strong votes once. Integrate from its left endpoint, retaining the original estimates at selected columns. This rule also terminates when an endpoint estimate is wrong.

Preassign strong votes on all legal edges. As in (5), any strong or anchor mistake has probability at most $`\eta/32`$ in total. Outside that failure, an interior site can be wrong only if at least two initial votes in its segment are wrong. For each site the extra probability is at most $`\binom{s}{2}3^{-2u}\le\eta/512`$. No union over all segments is needed.

Each segment needs replacement with probability at most $`s3^{-u}+\eta/32`$, even allowing endpoint errors. With $`b=B^2`$ the mean cost per site is at most

```math
2u+2g\left(\frac{1+k+s}{B}+s3^{-u}+\frac{\eta}{32}\right)+\frac{2a}{b}
\le L+2\log_3 L+O(1).
```

Here $`k/B=O(1/L)`$. Each possible vote has finite second moment for fixed slack. Apply the same independent-grid truncation and compression with the new mean bound. This gives coefficient one using only $`(1+o(1))B^2`$ available edges per square.

## Packed columns

For an upper bound even column zero alone suffices. Use one anchor vote at margin $a$ and vote along the first column and each row at margin $`v=\lceil L+\log_3(64B)\rceil`$. Each site needs fewer than $2B$ edge votes on its path, giving error at most $`\eta/64+2B\,3^{-v}\lt\eta/16`$. The spanning tree uses $`b-1`$ edge votes, so the mean is at most $`4L+O(1)`$ per site. Truncate and compress as before.

For the lower bound put $`d=B-1-2(k-1)`$, the number of sites in a row strictly after the last selected column. We have $`d/B=1-O(1/L)`$. Choose one of the $nB$ rows uniformly and independently. Sample the report errors $E$ on its final $d$ sites under uniform truth. Their law $P$ has divergence from independent Bernoulli errors of parameter $1/3$ at most $`m\eta\ln2/(nB)=B\eta\ln2=O(1)`$ by subadditivity on these disjoint tails, discarding all other sites, and convexity as in (3).

Choose a uniform suffix length $`t\in\{1,\ldots,d\}`$ and flip that suffix of the truth only. Its entering horizontal edge is the only measurement changed, including when $t=d$. Write $Z$ for $E$ with the same suffix flipped and $Q$ for the law of $Z$. The [suffix calculation, equations (4)–(8)](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/converse.md#which-alternative-words-to-test) gives

```math
\frac{(\ln3) T}{2nBd}\ge\mathsf I(t;Z)+D(Q\Vert P)\ge 2\ln d-O(1).
```

Here the first denominator counts all $nBd$ possible entering edges and the factor two for signed drift. Each chosen suffix has positive length, with no need for a singleton at the start of the sampled tail. To spell out the two lower bounds, the expected rank of the true suffix by Hamming distance under reference errors is at most $`1+2\sum_{j\ge1}(2\sqrt2/3)^j`$, since a competitor displaced by $j$ differs on $j$ sites. Bounded divergence thus gives bounded expected log rank and conditional entropy. For the marginal term use $`f(z)=1+(|z|-d/3)^2/d`$. Under the reference law the normalized deviations of $`|E|`$ from $d/3$ and $`|Z|`$ from $`d/3+t/3`$ have uniformly bounded exponential moments of their squares. The same divergence transfer bounds their actual second moments. Hence $`\mathbb E_P f=O(1)`$ and $`\mathbb E_Q\ln f\ge2\mathbb E\ln t-\ln(18d)-O(1)\ge\ln d-O(1)`$ by the square inequality in (8). This proves the displayed comparison.

After dividing by $m$ the lower bound is $`4(d/B)\log_3 d-O(1)=4L-O(1)`$. Concatenation gives the inner limits for both restrictions. The line obstruction survives on the exposed tails despite the other vertical comparisons.

## Finite check

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/columns.py`. The [check](columns.py) constructs both graphs for sides $27$, $81$ and $243$, with $`\eta=1/B`$. It compares degrees, checks every anchor distance, tests every suffix in a top, middle and bottom row of the packed graph and exhausts segment mistake sets in the spread graph. At side $81$ each graph has $8160$ edges, maximum anchor distance $160$ and degree counts $`(81,4781,119,1580)`$ for degrees one through four. The two final tails have lengths two and forty. These are finite checks of the proof inputs.
