# Rereading failed cells

Use the [model](converse.md) and write $`b=B^2`$, $`L=\log_3(1/\eta)`$. The construction spends $`L+O(1)`$ reads per site as the number of grids grows. At most $`2L+O(1)`$ reads per grid in the aggregate go to singletons. Both costs are hard caps. The main idea is to spend only a quarter of the usual log likelihood threshold on most edge votes. When the anchor and all high-confidence votes are correct, an undetected error at an interior vertex needs four or more mistaken initial edge votes.

## Stopped votes

Repeat one legal measurement until the difference of reply counts first has absolute value $u$, then take the majority. With a fresh independent stream, the error is $`1/(1+3^u)\le3^{-u}`$, the mean duration is at most $2u$ and the second moment is $`O(u^2)`$. Negating correctness signs pairs the good and bad stopping prefixes at probability ratio $`3^u`$. In a continuing stream of $r$ signs the mean sum is $r/2$. If still unfinished at $`r\ge4u`$, the sum is below $u$, an event of probability at most $`e^{-r/32}`$ by Hoeffding. Summing the tail gives the moment bound. Each reached sign has conditional mean $1/2$, so the expected final score is half the mean duration and at most $u$.

## The measurements on one grid

There are $`e=2B(B-1)`$ edges, of which $`r=4(B-1)`$ lie on the perimeter. Write $`w=e-r`$. The anchor is the upper left bit. Use the integer margins

```math
a=\left\lceil L+\log_3 64\right\rceil,\quad
g=\left\lceil L+\log_3(128b)\right\rceil,\quad
h=\left\lceil L/4+\log_3 32\right\rceil .
```

1. Vote on the anchor at margin $a$. Vote on every perimeter edge at margin $g$ and all other edges at margin $h$. Call the latter votes light and the edge votes at margin $g$ strong.
2. A face is one unit square. Its four true edge parities have XOR zero. While a face has XOR one and at least one remaining light vote, choose the first such face in row-major order. Replace all its remaining light votes by fresh strong ones on the same edges. Recompute the checks. Each replacement is permanent. The [nine-site control](experiments.md#which-local-errors-survive) shows why testing only the initial list of failures can leave an inconsistent result.
3. If an odd face remains when the loop ends, output private fair bits for the grid. Otherwise set the anchor to its voted value and integrate the edge labels. For example, follow the first column then each row. All unused vertical edges agree by induction across columns using the face checks. This gives one consistent estimate anchored at the voted corner.

For analysis preassign independent streams to the anchor, all $w$ light votes and all $e$ potential strong votes. Put $`\delta=3^{-h}`$ and $`\epsilon=3^{-g}`$. A union bound for **all** strong votes and the anchor gives failure probability at most

```math
3^{-a}+e\epsilon\le\eta/32 . \qquad (5)
```

If they are correct the loop must end with all faces even. An odd face whose four votes were strong would contradict their correctness. All perimeter sites are correct by integration around the perimeter. The remaining incorrect edge labels form a subset of the original light mistakes.

## Why the error near any given site is small

Draw the dual grid on unit face centers. Each nonperimeter primal edge corresponds to the unique dual edge crossing it. When the anchor and all strong votes are correct, take the dual edges corresponding to remaining mistakes. Every dual vertex has even degree by the face check. Decompose this finite edge set into simple cycles by following unused edges until a vertex repeats, deleting the resulting simple cycle and iterating. A nonempty even subgraph has minimum degree at least two on its support. Each cycle has length at least four because the dual grid is simple and bipartite.

Fix any interior site $v$. A wrong value there implies an odd number of incorrect edges on the row segment from the left boundary to $v$, since the left endpoint is correct. Some simple dual cycle crosses this segment an odd number of times. The full horizontal line through $v$ crosses that cycle an even number of times. Indeed its vertices are at half-integer heights and every crossing switches the side of the line. Thus the cycle also crosses to the right of $v$.

For a cycle of length $`\ell`$ with these properties, there are at most $`\ell`$ choices for a crossing edge to the left of $v$ within horizontal distance $`\ell`$. Such a crossing exists since a walk of length $`\ell`$ can span at most $`\ell`$ columns and the cycle reaches the right. Starting on that chosen edge directed upward, there are at most $`4^{\ell-1}`$ continuations. This overcounts freely and needs no boundary extension. All $`\ell`$ distinct corresponding light votes must have been wrong initially. Use their independence for a **fixed** cycle before any repairs. No independence is needed for surviving mistakes.

Consequently the joint probability of an error at $v$ and correctness of the anchor and every strong vote is at most

```math
\sum_{\ell\ge4}\ell(4\delta)^\ell\le 10(4\delta)^4\le10\eta/4096 . \qquad (6)
```

Indeed $`4\delta\le\eta^{1/4}/8\le1/2`$ and $`\sum_{j\ge0}(4+j)2^{-j}=10`$. The sum is local to the specified site. Counting all cycles anywhere on the grid would introduce a spurious area factor. Equations (5) and (6) give error below $`\eta/16`$ at every site. The argument permits many incorrect sites on a particular large grid.

## Paying for every path

Let $D$ count wrong preassigned edge votes, including unused strong votes. Every face selected for replacement has a wrong current edge and hence touches an edge with some mistaken preassigned vote. No face can be selected twice, and every edge is incident to at most two faces. At most $2D$ faces are selected and at most $8D$ light votes replaced. This holds even when strong votes fail.

Since the decision to take a strong vote precedes the use of its independent stream, the uncapped mean edge duration per grid is at most

```math
U=2hw+2g\bigl(r+8(w\delta+e\epsilon)\bigr). \qquad (7)
```

The second moment is bounded at fixed $`\eta`$ by including the durations of every potential vote. Use independent streams across grids for any fixed input. Impose separate total caps on the two kinds of reads,

```math
T_{\rm edge}=\lceil n(U+b)\rceil,\qquad
T_{\rm anchor}=n(2a+1).
```

Abort when a further read would exceed either cap. In the uncapped coupling, the means are at most $nU$ and $2na$ and the variances are $`O_\eta(n)`$ uniformly in the input. Chebyshev and the union bound give probability at most $`\eta/16`$ of abort for sufficiently large $n$ at fixed $`\eta`$. In particular the anchor bound charges the orientation on all paths.

Since $`2hw/b\le4h\le L+O(1)`$, $`g=O(L)`$, and $`L(1/B+\delta+\epsilon)=O(1)`$, the perimeter and replacements in (7) cost only $O(1)$ per site. The total cap per site is at most $`L+O(1)`$ with absolute additive constant. The singleton cap per grid is $`2L+O(1)`$.

## Compression and limits

Use one fixed report from the [line covering construction](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/construction.md#one-report-and-a-hard-cap). For clarity let $`p=1/3-\eta/4`$, $`j=\lfloor mp\rfloor`$. There is a fixed list of

```math
K=\left\lceil(m+1)2^m/\binom{m}{j}\right\rceil
```

centers covering every binary word within distance $j$. Indeed independent uniform centers miss each fixed word with probability at most $`e^{-(m+1)}`$, so the expected uncovered count is below one. The binomial estimate gives $`\log_2 K\le m(1-H_2(p))+O(\log m)`$. The derivative of $`H_2`$ on the relevant interval is at most two, leaving at least $`\eta/2`$ rate for these overheads. Thus $`\lceil\log_2 K\rceil\le q`$ eventually for fixed $`\eta`$.

After successful acquisition apply a fresh public uniform cyclic shift to the whole private estimate in a fixed ordering and XOR a public independent uniform mask. Send the index of a covering center, chosen by a fixed rule and padded to the report length. For any fixed site, conditional on acquisition, the shifted site is uniform independently of the masked word. The reader undoes the transformations at that site. Its compression error is at most $p$. A dyadic approximation to the shift within total variation $`\eta/16`$ suffices if coin tapes must be bounded. All physical reads precede these transformations. On abort send an ordinary fixed valid index. No additional control reaches the reader.

For every input and site the error is at most $`p+3\eta/16\lt1/3`$ including acquisition, timeout and optional rounding. This proves feasibility for all sufficiently large $n$ at each allowed slack.

Let $`T_n(\eta)`$ denote the optimal worst-path total. At fixed slack concatenate protocols on disjoint collections of grids. Their caps add, the sum of their report floors fits the joint floor and the reader knows the correct substring. For any feasible tile of $k$ grids take many copies, leaving between $s$ and $`s+k-1`$ grids, where every size at least $s$ is feasible. This bounded remainder costs vanishingly little per site as $n$ grows. Taking the infimum over feasible tile sizes proves existence of the inner limit. With [the lower bound](converse.md),

```math
\lim_{n\to\infty}\frac{T_n(\eta)}{nB^2}=L+O(1),\qquad
\lim_{\eta\downarrow0}\lim_{n\to\infty}\frac{T_n(\eta)}{nB^2\log_3(1/\eta)}=1 .
```

The same concatenation applies if minimizing the singleton cap alone among feasible protocols. Its limiting cost per grid is $`2L+O(1)`$ by (1) and the simultaneous construction. Neither limit interchanges the order of the two parameters.
