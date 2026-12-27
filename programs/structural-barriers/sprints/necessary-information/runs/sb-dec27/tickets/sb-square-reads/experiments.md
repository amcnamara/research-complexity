# Exact tests of repairs and a finite read cap

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/control.py` from the repository root. The [program](control.py) uses integer counts and rational inequalities throughout. Printed decimals are rounded down to eight places.

## Which local errors survive?

Use the upper left singleton as the anchor. Protect the four sides of the grid. Start with lighter votes on all remaining edges. Whenever a unit square has odd XOR and still has light edges, replace **all its remaining light votes** with fresh strong ones. Choose the first such face in row-major order and recalculate the checks. A replacement is permanent. If an odd face remains at the end, use independent fair output bits for the grid. Otherwise integrate the parities from the anchor.

On sides three and four, first suppose that all strong votes and the anchor are correct. Enumerate every possible set of initially wrong light votes. The entry in column $r$ counts sets of size $r$ leaving one or more wrong site values after repairs. The dash denotes an impossible initial weight.

| Side | Masks | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $3$ | $16$ | 0 | 0 | 0 | 0 | 1 | — | — | — | — | — | — | — | — |
| $4$ | $4096$ | 0 | 0 | 0 | 0 | 4 | 24 | 65 | 97 | 89 | 48 | 13 | 5 | 0 |

At weight four the surviving patterns are exactly the four incident edges of one interior site. Such a flip passes every check. The code verifies consistency on every edge and correct reconstruction on the whole boundary.

**One round fails even on nine sites.** Number the sites from zero to eight by rows. Let the edges from the center $4$ to $1$, $3$ and $5$ be wrong. Only the bottom two faces fail. Replacing the light edges of just those faces leaves the edge from $1$ to $4$ wrong. Both upper faces now fail. Under the stated sequential rule the processed faces are $2,0,1$ in zero-based order and the output is correct.

## All votes noisy

A vote stops at absolute margin $h$ in repeated independent replies of accuracy $3/4$. Its probability of error is $`p=1/(1+3^h)`$ and its mean cost is $`2h(1-2p)`$. Indeed sign reversal pairs opposite terminal paths at probability ratio $`3^h`$. The stopped sum of correctness signs has mean half the expected length by the fresh drift. A run of $2h$ consecutive correct replies forces termination from any active state, ensuring finite moments.

On the three by three grid use $h=1$ on light edges and $h=3$ for the perimeter, repairs and anchor. Pre-sample the **outcomes** of the four light votes and twelve possible strong edge votes, including unused copies. Each light mistake set of size $r$ and strong mistake set of size $s$ receives mass

```math
\frac{3^{4-r}27^{12-s}}{4^4\,28^{12}} .
```

The code sums all $`2^{16}`$ patterns and includes the independent anchor error $1/28$ analytically. Only votes actually taken cost reads. Each strong vote is selected before its fresh noise is seen, so expected cost uses the ordinary vote mean times the expected number selected. Error masks give the same results for every truth. Inconsistency gives conditional error $1/2$ everywhere. The pointwise raw errors, before compression or a timeout, are

```math
\begin{pmatrix}
0.16941321&0.17121177&0.17281269\\[0pt]
0.17121177&0.17421198&0.17261588\\[0pt]
0.17283167&0.17265394&0.17353180
\end{pmatrix}.
```

The center is worst at $`10113801474276817/58054566272303104`$. The mean read count is $`68119525815348173/1036688683433984`$, about $65.71$. These two small sides isolate the local calculation outside the assigned range.

## One complete grid within the assigned range

Take $`\eta=1/20`$, $B=20$, $n=1$ and $m=400$. The report floor is $q=52$ using $`H_2(1/3)=\log_2 3-2/3`$. The program checks this by comparing integer powers. Use margins four on the $684$ light edges, twelve on strong edges, and six at the anchor. Set a hard maximum of $25000$ reads. The following bounds certify feasibility for every input and position. They do not assert finite optimality.

* Pre-sample the $760$ possible strong votes and one anchor vote. Their combined failure probability is at most $`760/(1+3^{12})+1/(1+3^6)`$ by a union bound. With those votes correct the dual-cycle estimate bounds each site's remaining error by $`10(4/82)^4`$.
* For time, include even unused votes. Extend each independent stream until the signed correctness score first reaches **positive** margin, a duration at least the actual two-sided one. Concatenating these stopped streams has the law of fresh correctness signs stopped on reaching the sum of the margins. This follows by splitting a fresh stream successively at each positive target. Here the sum is $`684\cdot4+760\cdot12+6=11862`$. If that time exceeds the cap, the signed score at the cap is below $11862$. Sum the exact binomial probability of at most $18430$ correct replies out of $25000$.
* On success report the index of the nearest of $`2^{52}`$ fresh independent uniform public words, using list order to break ties. A timeout uses the first valid index. Relative to any fixed estimate the list of differences is uniform and symmetric in positions. The compression error at each site is the mean minimum Hamming distance divided by length. For $`V_j=\sum_{k=0}^j\binom{m}{k}`$ this gives

```math
\frac1m\sum_{j=0}^{m-1}(1-V_j/2^m)^{2^q}
\ \le\ \frac1m\sum_{j=0}^{m-1}(1+2^q V_j/(64\cdot2^m))^{-64}.
```

The bound uses $`1-x\le e^{-x}`$ and $`e^x\ge1+x`$. Round each rational summand on the right **up** to a multiple of $`2^{-64}`$ before averaging. The bounds for compression, undetected cycles, strong votes including the anchor, and timeout are respectively below $0.298049$, $0.000057$, $0.002800$ and $0.000002$. Their sum is below $0.300908$, hence below $1/3$. No side information about which sites were repaired or whether time expired reaches the reader.
