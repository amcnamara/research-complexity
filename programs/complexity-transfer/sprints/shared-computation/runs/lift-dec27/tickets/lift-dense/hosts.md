# Sharp cost for typical prescribed cubic hosts

**Candidate result.** Let $H$ be uniform among labeled simple cubic graphs on $`v=2N/3`$ vertices, $v$ even. With probability tending to one, **every** [full zero-error affine reduction](subspace.md) onto $H$ from an expanding simple cubic source has

```math
n=O_\rho(N/\log N).\qquad (1)
```

This holds simultaneously for all source graphs, all $`M\ge3`$, public charges, arbitrary binary selectors of the whole row, arbitrary affine table slots and fixed vertex decoders. It also holds under any of the following restrictions of the uniform law, separately or together.

* Prescribe girth exactly $g$, or at least $g$, for $`g\ge3`$ with $`144\cdot 2^g+2\le v`$.
* Require edge expansion at least $`10^{-5}`$.

The failure probability for (1) is at most $`\exp(-\Omega(N/\log N))`$, uniformly in this range. This includes small girths. For a fixed alphabet the order is attainable on every expanding host by the existing literal construction, for source expansion bounded below by an absolute constant. In particular, a reduction saving a growing factor over $`ng`$ requires an exceptional host. The unrestricted **worst-case** question remains equivalent to the [binary rank estimate](proof.md).

## Pay for a set hitting the short cycles

Let $`3\le L\le\log_2 N`$ be an integer. Let $`t_L(H)`$ be the minimum number of edges whose removal leaves no cycle shorter than $L$. The deterministic bound needed is

```math
n\le C_\rho\big(N/L+b(H)+t_L(H)\big),\qquad (2)
```

with $`b(H)`$ as in the [marked argument](proof.md).

To see this, restrict to ternary addresses as before. On a largest class of rows, fix the selectors on all $`t_L(H)`$ edges simultaneously. This costs at most $`t_L(H)`$ bits in deficiency. Give those edges identical copies of their selected slots. In particular their possibly dense affine contributions remain in every defect. All active selectors from now on belong to a graph with girth at least $L$.

Start with zero auxiliary space and restore the [projection probability bound](proof.md#keeping-enough-address-choices) by fixing address patterns. Then run the same rounds up to $`\rho n/24`$ fixed addresses, including any fixed in this initial repair. The path test uses $L$ in place of the girth. Indeed all variable coefficients live on the edges with nonconstant selectors. The fixed edges do not enter supports, paths or local cycle counts. Under $`N\lt nL`$ the order estimate for the retained source holds since $`u\gt n/3\gt N/(3L)\ge 2^L/(3L)`$. This supplies the exponential size comparison in the [earlier proof at 170abf95f](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#the-two-inputs-to-the-count). All other uses of girth are on the remaining host subgraph. Marked losses still charge $`b(H)`$ since that subgraph sits inside $H$.

With the [fourfold deficiency accounting](rounds.md#accounting-for-all-projections-in-a-round), initial repairs plus the integer deficiency after them cost at most $`4t_L(H)`$. Consequently

```math
\rho n/24\le4t_L(H)+9\big(b(H)+N/(\alpha_\rho L)\big)
```

in the nontrivial case. This also covers an initial repair reaching the threshold by itself. The cases of bounded $L$ and $`N\ge nL`$ give (2) directly.

## Two exceptional events

First work with a uniform pairing of $`3v=2N`$ stubs, three per vertex. Each simple cubic graph on these vertices has the same number of pairings. Set $`L=\lfloor(\log_2 N)/2\rfloor`$ and take sufficiently large $N$. By the [all-minors bound](minor.md), the probability that $`R(H)\ge16N/\lfloor\log_2 N\rfloor`$ is at most $`2^{-8N}`$. On a simple outcome outside this event $`b(H)\le2R(H)=O(N/\log N)`$.

The probability of $`t_L(H)\gt N/\log_2 N`$ is at most $`\exp(-\Omega(N/\log N))`$. Include loops and pairs of parallel edges as cycles of lengths one and two. A maximal collection of edge-disjoint cycles shorter than $L$ gives a hitting set by taking all their edges. The cycles are vertex-disjoint since the graph is cubic. Thus failure requires at least

```math
r=\left\lceil N/(\log_2 N)^2\right\rceil
```

vertex-disjoint cycles shorter than $L$. For an ordered list of lengths summing to $j$, there are at most $`(6v)^j`$ descriptions by vertices and ordered incident stub pairs. Every valid description requires $j$ specified pairs. Their probability is at most $`(2N-2rL)^{-j}`$. Divide by $`r!`$ to remove ordering of the cycles. For large $N$ we get the probability bound

```math
\frac1{r!}\left(\sum_{\ell=1}^{L-1}3^\ell\right)^r
\le \left(\frac{\mathrm e N^{0.8}}{r}\right)^r
=\exp(-\Omega(N/\log N)).
```

Together with (2) these two estimates prove the claim as soon as the cost of conditioning is controlled. When the prescribed girth exceeds $L$, the second exception is impossible and the stronger first tail suffices.

## Ordinary graphs and smaller prescribed girth

For $`3\le g\le L`$ we show that **simple, exact girth $g$ and expansion at least $`10^{-5}`$** has probability at least $`\exp(-o(N/\log N))`$ in the pairing model. This lower bound also suffices for every weaker conditioning in this range.

Prescribe the stub pairs of a single $g$-cycle. This costs a factor at most $`(2N)^g`$ in inverse probability. With these pairs fixed, the expected number of cycles shorter than $g$ on other vertices is $`O(2^g)`$. Indeed at length $`\ell\lt g`$ the preceding description bound is at most

```math
\left(\frac{6v}{2N-2g-2\ell}\right)^\ell\le 2\cdot2^\ell
```

for large $N$, since $`g=O(\log N)`$. Cycles meeting the prescribed vertices number at most $`O(g2^g)`$ deterministically by counting forward walks from these vertices without immediate reversal. With probability at least half there are at most $`T=O(g2^g)`$ short cycles.

While one remains, remove a nonprescribed edge $xy$ of such a cycle and a nonprescribed edge $ab$ on no short cycle and outside the two radius-$`g-1`$ balls around $x,y$. The second edge exists since at most $`O(gT+2^g+g)=o(N)`$ edges are excluded. Insert $`xa,yb`$ on the freed stubs. A short cycle using just one new edge contradicts the distance test. One using both must use crossed long paths or an alternate path between $a,b$ of length at least $`g-1`$. This also works when $`x=y`$. Thus the short cycle count decreases. At most $T$ repairs suffice. The inverse history is specified by the number of steps and at most four stub names per step, so the conditional cost of imposing girth at least $g$ is at most $`2(T+1)(2N)^{4T}`$ in inverse probability. Together with the prescribed cycle the logarithmic cost is $`O(\sqrt N(\log N)^2)`$.

### Expansion under this conditioning

Write $`\epsilon=10^{-5}`$. First take a set of size $`v^{3/4}\le s\le v/2`$ and let $`p=s/v`$. In the original pairing model the union bound at size $s$ for at most $`\epsilon s`$ crossing edges is

```math
{v\choose s}
\sum_{j\le\epsilon s}
\frac{{N\choose j}2^j {N-j\choose (3s-j)/2}}{{2N\choose 3s}},
```

omitting nonintegral choices. Indeed assign the $`3s`$ stubs on this side to uniformly random places in a list of $N$ pairs. With $`H_2`$ the binary entropy, the last numerator binomial is at most $`2^{N H_2(p)}`$, since its lower entry is at most $`Np`$. The denominator is at least $`2^{2N H_2(p)}/(2N+1)`$ by the largest term in the binomial law with parameter $p$. The sum of the first two factors inside the sum is at most $`(2\mathrm e N/(\epsilon s))^{\epsilon s}`$, by evaluating the binomial theorem at $`\epsilon s/N`$ and using $`2^j\le2^{\epsilon s}`$. Since $`vH_2(p)\ge s\log_2(v/s)\ge s`$, the whole expression is at most

```math
(2N+1)2^{-0.49 vH_2(p)}.
```

The sum over these sizes still tends to zero after the conditioning cost just proved.

For $`1\le s\lt v^{3/4}`$, work directly with the uniform pairings containing the prescribed cycle and having girth at least $g$. After fixing at most $`3s`$ further pairs with positive probability, the chance of a specific further pair of unused stubs is at most $`1/N`$. This is the [conditional partner switch](expansion.md#conditional-estimate-for-a-partner) on stubs. In a completion with that pair choose a second, oriented nonfixed pair outside the two balls and reconnect. There are at least $`2N-2g-6s-O(2^g)\ge N`$ choices, the inverse is determined by the partners of the specified stubs, and girth is preserved.

For a set with $a$ prescribed cycle vertices, at most $a$ internal edges are already present. A bad cut therefore requires at least $`k=\lceil(3-\epsilon)s/2-a\rceil`$ further internal pairs. Among at most $`3s`$ stubs, the number of ways to name them is at most $`(3s)^{2k}/k!\le (C s)^k`$ since $`k\ge0.49s`$. The number of sets is at most

```math
{g\choose a}{v\choose s-a}\le g^a (\mathrm e^2)^s(v/s)^{s-a}.
```

For the last estimate use $`(s/(s-a))^{s-a}\le\mathrm e^s`$ with the empty choice handled directly. Multiplying by $`(Cs/N)^k`$ and summing over $a$ gives an upper bound $`(C' g(s/v)^{0.49})^s`$. Summing over $s$ tends to zero. Thus expansion holds with conditional probability tending to one. The same expansion proof works for ordinary simple cubic graphs with no prescribed pairs and $`g=3`$ in the partner switch. The inverse probability of simplicity is bounded above by the earlier cost of prescribing a triangle and removing shorter cycles.

## Larger prescribed girth

Now let $`L\lt g`$ and $`v\ge144\cdot2^g+2`$. We only need an event of probability at least $`2^{-6N}`$ with the required properties.

Place a directed Hamilton cycle on the $v$ vertices, with a fixed starting vertex, and prescribe a chord from that vertex to its successor $`g-1`$ steps around the cycle. Choose a uniform perfect matching on the $`v-2`$ remaining ports. First count cycles of length $`\ell\lt g`$. Length one is impossible. For cycles avoiding the chord, record a cyclic word with a starting position and direction, using a forward step, backward step or matching step. There are at most $`3\cdot2^{\ell-1}`$ words by excluding immediate reversals. A cycle must use a matching step. For each word rotate at a deterministically chosen such step so it comes last. Starting at any of $v$ vertices, reveal the path, requiring simplicity. The last random step has conditional probability at most $`1/(v-2-2\ell)`$ of closing. If closing is impossible the bound holds as well. Each unoriented cycle is counted $`2\ell`$ times, since for each original word the rotation retains a bijection of rooted walks. This includes a pair of parallel edges of distinct types.

For a short cycle using the chord start by traversing the chord in a fixed direction. At least one remaining step must use the random matching since the fixed graph has girth $g$. There are at most $`2^{\ell-1}`$ possible words after the chord. The last random step has a specified target determined by the final segment along the Hamilton cycle, so the same probability bound applies. Altogether the expected count at length $`2\le\ell\lt g`$ is at most

```math
\frac{3\cdot2^{\ell-1}v}{2\ell(v-2-2\ell)}
+\frac{2^{\ell-1}}{v-2-2\ell}
\le 2\cdot2^\ell/\ell .
```

Summing gives at most $`6\cdot2^g/g`$ since consecutive terms decrease by a factor at most $`3/4`$ going backwards. With probability at least half there are at most $`T=\lfloor12\cdot2^g/g\rfloor`$ short cycles. As before remove one random matching edge of a short cycle and one clean distant matching edge, and reconnect. At most $`12\cdot2^g`$ matching edges lie on short cycles and fewer than $`6\cdot2^g`$ meet the forbidden balls. The matching size is at least $`72\cdot2^g`$. Hence the repair always works and the chord remains. For this matching the inverse history uses at most four **vertex** names per step. The probability of attaining girth exactly $g$ is at least

```math
1/(2(T+1)v^{4T})\ge2^{-2v}.
```

Indeed $`2^g\log_2(v)/g\le v/40`$ by the lower bound on $v$ and monotonicity of $`\log_2(v)/v`$ here. Also $`T\le v/36`$. Conditional on this girth, expansion at least $`10^{-5}`$ has probability at least half by the [port matching proof](expansion.md#excluding-small-boundaries). Its hypotheses hold on the cycle with chord. The two degree-three vertices have distinct private neighboring ports on the longer arc, and the base is connected.

Return to the original uniform pairing. There are $`(v-1)!`$ directed Hamilton cycles starting at the fixed vertex, $`6^v`$ ways to choose their ordered stubs, and $`(v-3)!!`$ matchings of the remaining stubs after the prescribed chord. A full pairing has at most $`6^v`$ such descriptions, since the ordered cycle stubs determine the cyclic ordering. The fraction with the desired girth and expansion is at least

```math
\frac{(v-1)!(v-3)!!}{(3v-1)!!}\,2^{-2v-1}\ge2^{-6N}.
```

For example the factorial ratio is at least $`1/(3v^2(3\mathrm e)^v)`$ using $`v!\ge(v/\mathrm e)^v`$. Thus even under this conditioning the all-minors exception has probability at most $`2^{-2N}`$. This finishes (1).

## What the threshold measures

By [Chuzhoy and Nimavat, Theorem 1.1, v2](https://arxiv.org/pdf/1901.09349v2#page=3), every bounded-degree expander on $v$ vertices contains every graph of vertex-plus-edge size at most $`c v/\log v`$ as a minor, with $c$ depending on the two fixed bounds. We use its existence assertion. The [literal router at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#a-cubic-router-for-any-source) has size $`O_M(n)`$ for every connected cubic source. For fixed $M$ every source with $`n\le c_M N/\log N`$ therefore fits in every host of expansion at least $`10^{-5}`$ for a sufficiently small constant. Use a median of the at most three endpoints within each branch tree. The resulting disjoint arms realize a subdivision. Copy each edge's slots and selector along its path, put zeros on unused edges and transfer public charges by fixed path flips. This is the [startup routing argument at 5818c8aaf](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md). It gives no extra address or guessed information. The [expanding source family](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#sources-meeting-all-the-graph-hypotheses) permits sizes of order $`N/\log N`$.

The upper limit (1) on the size of an expanding source holds even when allowing arbitrary affine slots. The matching attainment uses only literals. It applies to ordinary simple cubic hosts with high probability by the expansion estimate, and deterministically whenever the host expansion condition holds. For the law conditioned just on a large prescribed girth, the upper limit still holds, without an assertion here that this law typically expands. These conclusions concern the source size available to this reduction. They give no upper bound on host rectangle complexity.

The derivations here are hand proofs. [Histogram.lean](Histogram.lean) checks the count used in the minor estimate and [Rounds.lean](Rounds.lean) the rank and integer deficiency accounting, under the respective hypotheses described in those notes. Neither proves the probabilistic conditioning or the path lemma.
