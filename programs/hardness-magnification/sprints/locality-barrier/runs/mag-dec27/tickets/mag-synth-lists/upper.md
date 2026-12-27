# Matching upper bound on every positive list

This refines the supervisor's [three-pin decision proof](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md). We keep that construction and its resources. We impose stronger conditions on the choice of the same incidence graph. The estimate below controls **every** positive list, including lists without the zero table.

Let $`N=2^n`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$, with binary logs. For any nonempty family $Y$ at this length with $`\log|Y|\le h`$, where $`n^2\le h=O(n^2\log n)`$ is an integer, the construction can be chosen with

```math
 \begin{aligned}
 Q&\le(3+o(1))L,\qquad W_{\rm total}\le(3+o(1))N,\\[0pt]
 A&\le B,\qquad J\le(2+o(1))n/\log B,\\[0pt]
 b&\le (1+o(1))\,\frac{h\log B}{n}.
 \end{aligned}
 \qquad (1)
```

Here $b$ is the log of the largest positive list at the affine interface. Charge one per Boolean call and every pin, including repeats and tags. $A$ is the maximum arity and $J$ the maximum number of calls on a path. There are two shared constants and one unrestricted language per family. No projection vector is required. For the square slice take $`h=H+O(s)`$ by [the catalog bound](lower.md#model-and-transition), $`s=n^2`$ and $`H=s\log s`$. This gives $`b\le(8+o(1))n\log^2 n`$.

## Two extra conditions on the graph

Use the supervisor's independent uniform edges between two parts each of size $`m=\lceil(1+n^{-1/3})L\rceil`$. Label a table by the parity at every vertex. Write $`A_0`$ for this binary linear map.

**Diameter.** Put $`K=\lceil (2+1/\log n)h/n\rceil`$. For a fixed difference of weight $j$ to vanish on one side requires a pairing within equal buckets, impossible for odd $j$. For even $j$ the number of pairings is at most $`j^{j/2}`$ and each pairing succeeds with probability $`m^{-j/2}`$. The sides are independent. Thus

```math
 \Pr[A_0 v=0]\le(j/m)^j \qquad (|v|=j>0).
 \qquad (2)
```

Use this for $`K\le j\le m/2`$. Concavity puts the minimum of $`j\log(m/j)`$ at an endpoint. At $K$ it is at least $`2h+\Omega(h/\log n)`$ since $`\log(m/K)=n-O(\log n)`$. The other endpoint costs $`m/2\gg h`$. For $`j>m/2`$ the [one-side sign estimate](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#two-parity-readings) gives $`\exp(-\Omega(m))`$. A union over at most $`2^{2h}`$ positive pairs gives, with probability tending to one, diameter less than $K$ in every positive fiber. The improvement here is to use both sides at the small-distance endpoint.

**A weighted count.** Take $`\lambda=1/(4B)`$. The expected weighted number of differences mapping to zero satisfies

```math
 \mathbb E\sum_{A_0 v=0}\lambda^{|v|}
 \le 1+\sum_{j=1}^N\binom Nj(j/m)^j\lambda^j
 \le \sum_{j\ge0}(e/4)^j\lt4.
 \qquad (3)
```

Here (2) remains a valid, possibly loose bound even for $`j>m`$. By Markov the sum is at most eight with probability at least one half. The diameter, degree and short-cycle conditions of the supervisor proof hold jointly with probability tending to one. Fix a choice meeting all these conditions and (3)'s bound of eight. Report removed edges separately as in that proof. Write $M$ for the resulting record map. Its kernel lies in the old kernel since removed bits together with the new parities determine the old parities. Both extra conditions persist.

## A diameter bound pays half the exponent

For every binary linear map $M$ into $r$ bits and $`0\le\lambda\le1`$,

```math
 \sum_{Mv=z}\lambda^{|v|}
 =2^{-r}\sum_{a\in\{0,1\}^r}(-1)^{a\cdot z}
     \prod_{i=1}^N (1+(-1)^{(M^\top a)_i}\lambda)
 \ \le\ \sum_{Mv=0}\lambda^{|v|}.
 \qquad (4)
```

Expand the equality indicator in binary characters and sum independently in each coordinate. Every product is nonnegative, so replacing all signs by plus gives the upper bound. The same estimate holds on a subset of columns with the original zero sum as an upper bound, by extending with zeros. Rank deficiencies cause no problem.

Choose a positive list for one fixed record and a pair $`y,y'`$ attaining its diameter $`d\lt K`$. Let $S$ be their $d$ differing coordinates. For every member $x$ put $`v=x+y`$. Then

```math
 2|v_{\bar S}|=|x+y|+|x+y'|-d\le d.
```

There are at most $`2^d`$ patterns of $v$ on $S$. After fixing one, $`Mv=0`$ prescribes the image of the remaining part. By (3) and (4), there are at most $`8(4B)^{d/2}`$ choices of that part, since each has weight at most $`d/2`$ and contributes at least $`\lambda^{d/2}`$. Thus the logarithm of this list is at most

```math
 d+3+\frac d2\log(4B)
 \le(1+o(1))\frac{h\log B}{n}.
```

This includes singleton lists. The affine compression in the decision construction is injective on positive records. Consequently passing the compressed identifier and the record for its checks preserves these lists exactly. The bound uses no assumption on the distribution of positives inside a list.

## Accounting after the refinement

The supervisor's constants for flags, short cycles and validation can stay unchanged. This is important because a negative with a plausible compressed identifier need not have the indicated record.

* Take $`k=\lceil16h/n\rceil`$, $`g=\lfloor n/(10\log B)\rfloor`$ as in [the source](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#one-flag-per-block). The maximum load is at most $`B-c`$ for a header $`c=O(n)`$. There are at most $`N^{1/3}`$ removed bits. The graph's $`2m`$ endpoint readings and these identities cost $`(2+o(1))L`$ calls and at most $`(2+o(1))N`$ pins. The removed bits are paid and the record is affine.
* The [sparse detector and compression](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md) now run on $`O(L)`$ bits. They take $`o(L)`$ gates and $`o(N)`$ pins, producing the $`2h+2`$ bits of an identifier after at most $`(1+o(1))n/\log B`$ levels including the endpoint layer. The record is checked against this identifier chunk by chunk. These are genuine tests in the suffix.
* In parallel with record validation each raw chunk of width at most $`B-c-(2h+2)`$ is compared to the selected representative. This costs another $N$ raw pins and $`o(N)`$ side pins. For equal records, the difference is even. The source's random placement distinguishes all even sets up to $`2k`$ by their touched chunks and prevents any larger even set from hitting at most $k$ chunks. The two union bounds use $`gn\gg k\log n`$ and $`j-k\ge j/2`$ for $`j>2k`$. They apply to the fixed refined graph. Thus at most $k$ flags identify the actual difference, with validity and overflow checked separately.
* The [routing and verification count](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#routing-and-verification) includes all output digits. The saturated count uses $`w=\lceil\log(k+2)\rceil`$ bits per node and arity in children of order $`B/w`$. Its logarithm is $`(1-o(1))\log B`$. The flag measurements have $`O(hL)=o(N)`$ leaf incidences. The two parallel branches add at most $`(1+o(1))n/\log B`$ levels including aggregation, with $`o(L)`$ remaining gates. The final bit tests membership of the reconstructed word.

This proves (1) using the pinned decision construction. All choices are fixed before seeing the input. The weighted count and diameter estimates are existence conditions, with no extra gate to test them.

**Conclusion for square MCSP.** For every fixed $`0\lt\delta\lt1`$, restricting total pins to at most $`(4-\delta)N`$ in the stated model gives optimal leading list cost $`(8+o(1))n\log^2 n`$ by [the nonlinear reader lower bound](coefficient.md). The same holds if the restriction is only on raw pins. At list cost $`o(H)`$ no fixed saving below $`3N`$ raw pins is possible by [the one-reader estimate](lower.md#evaluating-the-tradeoff). Thus (1) also attains the leading three for this list regime. An exact cap of $`3N`$ including all lower-order terms is not asserted.
