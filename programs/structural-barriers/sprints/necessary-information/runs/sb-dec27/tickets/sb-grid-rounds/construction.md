# How to fit the evidence into one or two lists

Use the [model and notation of the converse](converse.md). The two constructions share a fixed-rate compression step. Each first produces a private estimate with small pointwise error. Nothing about the list choices or the completion status is sent separately.

## Common geometry and strong votes

There are $`e=2B(B-1)`$ grid edges and $`r=4(B-1)`$ perimeter edges per square. Call the upper left bit its anchor. A strong vote is a **fixed** list of

```math
g=\left\lceil (L+\log_3(256b))/c\right\rceil
```

replies with majority decision, breaking a tie deterministically. As in [(2)](batch.md#fixed-counts), the signed sum $`S_g`$ has positive signs for correct replies. Its nonpositive tail is at most $`3^{-cg}`$ by Markov applied to $`3^{-S_g/2}`$. Preassign independent potential strong votes to every edge and to the anchor. Even including unused copies, their probability of any mistake in one grid is at most $`(e+1)\eta/(256b)\le\eta/64`$. Both constructions protect every perimeter edge by a strong vote in the first list. These edges together cost $`O(BL)`$ per grid. The remaining edges will be called interior edges, including edges running from a boundary site into the interior.

Use the [square crossing argument](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/construction.md#why-the-error-near-any-given-site-is-small). An edge labeling integrates to a word from an anchor if its XOR on each unit face is zero. Follow the first column and then every row. The remaining edges agree by induction across the faces. With correct perimeter, errors relative to the true parities are dual edges between face centers with even degrees. Deleting simple cycles successively decomposes them. Their lengths are even and at least four. If the anchor is also correct, all boundary values are correct. For any wrong interior site $v$, at least one cycle crosses its row an odd number of times to its left, hence also to its right by closedness. For length $`\ell`$ there are at most $`\ell 4^\ell`$ candidate cycles for this site. Start at an upward crossing at most $`\ell`$ columns to the left and overcount by four choices per step. This count is independent of the grid area.

## One list

Define $`F=(L-\frac12\log_3 L)/c`$ and take

```math
k=\lceil(F+C)/4\rceil
```

independent reads per interior edge. Use $4k$ reads of the anchor with majority decision. Here $C$ is an absolute positive constant chosen below. The entire list is fixed in advance. Keep **all** replies on interior edges. Choose an integrable labeling agreeing with the perimeter decisions and minimizing the number of disagreements with the interior replies. Break ties by a fixed order. If impossible, use a default grid. Integrate using the anchor decision.

When the perimeter is correct the true labeling is feasible. Consider any simple cycle in the dual error decomposition. Toggling exactly those edge labels preserves every face check and the perimeter. It changes every affected label from wrong to correct. Optimality thus forces $`S_{k\ell}\le0`$ on its $`k\ell`$ original reads. This would not follow from a count of edge majorities alone.

For each site apply (2) to each fixed cycle **before** selection and to the anchor. The combined probability bound for anchor failure or a cycle witnessing a site error with correct perimeter and anchor is

```math
\frac{A\,3^{-4ck}}{\sqrt{4k+1}}+
\sum_{\ell\ge4}\ell4^\ell\,\frac{A\,3^{-ck\ell}}{\sqrt{k\ell+1}}
\le C_1\,3^{-4ck}/\sqrt{k+1}
\le C_2\,3^{-cC}\eta .
\qquad (8)
```

For large $L$, $`4\cdot 3^{-ck}\le1/2`$, giving the first inequality by summing a geometric series with a linear weight. The last uses $`3^{-cF}=\eta\sqrt L`$. The constants are uniform for $`C\ge0`$ and sufficiently large $L$. Choose $C$ so that (8) is at most $`\eta/64`$. Adding the perimeter failure probability gives error at most $`\eta/32`$ at every site. The total read count per site and the singleton count per grid are respectively

```math
\frac{(e-r)k+rg+4k}{b}\le F/2+O(1),\qquad 4k=F+O(1). \qquad (9)
```

## Two lists

Fix any $`\xi\gt0`$. Use a first list of $t$ replies on each interior edge, $4t$ on the anchor and the strong perimeter votes, with

```math
t=\left\lceil\frac{L+(1+\xi)D}{2}\right\rceil,\qquad
H=\lceil L+\log_3(2^{36})\rceil,\qquad
\delta=3^{-H/6}\le\eta^{1/6}/64 .
```

Initial decisions are majorities. The **margin** of an edge is the absolute difference of its two reply counts. This is observable and equals the magnitude of the correctness score. Use the same definition at the anchor.

### What to request

Make the following choices entirely from the first replies.

1. Request a fresh strong anchor vote if its margin is below $H$.
2. Mark each interior edge of margin below $H/6$. At each interior vertex, if the **sum** of the four incident margins is below $H$, mark all four edges. These are all interior edges.
3. Seed every face with odd initial XOR or incident to any marked edge. For every face within dual graph distance at most $17$ of a seed, request a fresh strong vote on each incident interior edge, without duplication. This includes every marked edge.

These requests, subject to the cap below, form the entire second list. The star test in step 2 avoids requiring all four incident votes individually to reach $H/4$. That distinction matters at the scale $D$.

### What to do with the replies

Replace the anchor if requested. Replace every marked edge by its strong vote. For the remaining computation, while a face has odd XOR, choose the first such face in row-major order and replace all its remaining initial votes by the strong copies already obtained. If a needed copy is absent or the face has no replaceable edge, return a default grid. Each replacement is permanent. After all checks pass, integrate from the anchor. These are operations on stored replies only. The computation never extends the second list.

### How far a repair can travel

Analyze the uncapped rule first. Suppose the strong votes are correct. Immediately after replacing marked edges, every odd face is a seed. Any still wrong edge has an initial signed score at most $`-H/6`$. For a fixed edge this event has probability at most $`\delta`$ by $`\mathbb E3^{-S_t}=1`$. The score events are independent across distinct edges. We use these unconditional events as witnesses and do not condition their probabilities on the adaptive selection.

Every odd face encountered is reachable from a seed along dual edges of those initial high-margin mistakes. Indeed a face can become newly odd only across an edge whose value just changed, hence an initial mistake that strong replacement corrected. Reachability follows by induction, allowing edges already corrected on the witnessing path. No face with solely strong votes can be odd. Therefore if a needed copy is absent, some encountered face is farther than $17$ from every seed. A simple path of initial high-margin mistakes reaching it has a prefix of length $18$. With at most $b$ starting faces, its probability is at most

```math
b(4\delta)^{18}\le 2\eta/16^{18}, \qquad (10)
```

since $`b\le2/\eta^2`$. This pays for the missing copies without requiring a new round. The radius is a convenient sufficient constant.

### Which consistent mistakes remain

The probability that an unrefreshed anchor is wrong is at most $`3^{-H}`$ by the same likelihood identity. When the strong votes and anchor are correct and the computation has succeeded, remaining mistakes decompose into dual cycles of original wrong votes.

* A length-four dual cycle is precisely the four edges around one interior vertex. All four must have escaped marking. If all are wrong, their signed sum is at most $-H$ by the star test. For a fixed star this costs at most $`3^{-H}`$ by Markov on $`3^{-S_{4t}}`$.
* A longer cycle has length at least six. Every one of its distinct edges must be an initial high-margin mistake. A fixed cycle costs at most $`\delta^\ell`$.

Thus, beyond the anchor, strong failures and (10), the probability of a wrong value at a given site is at most

```math
4\cdot4^4\,3^{-H}+\sum_{\ell\ge6}\ell(4\delta)^\ell
\le 1024\,3^{-H}+14(4\delta)^6 .
\qquad (11)
```

For the sum use $`4\delta\le1/2`$ and $`\sum_{j\ge0}(j+6)2^{-j}=14`$. The union of all charged events, including the strong failures and (10), costs less than $`\eta/32`$ pointwise.

### Paying for long second lists

An interior edge margin below $H/6$ has probability exponentially small in $L$ by Hoeffding, since $`t/2=L/4+o(L)`$. Each initial sign error has probability at most $`3^{-ct}`$ on an interior edge and $`3^{-cg}`$ on the perimeter. The probability of a star being marked by its sum test is at most $`\Pr(S_{4t}\lt H)`$, because the sum of absolute margins dominates the signed sum. This same upper bound applies to the probability of an anchor request. By [(4)](batch.md#moderate-deviations-of-the-first-count),

```math
\Pr(S_{4t}\lt H)\le L^{-(1+\xi)^2/2+o(1)}=o(D/L).
```

An odd initial face needs a mistaken edge. Each marked edge or initial mistake is incident to at most two faces, and a seed reaches at most $`35^2`$ faces at the stated radius. Hence the mean second-list edge cost per grid is $`o(bD)`$, and the mean singleton cost there is $`o(D)`$, after charging $`g=O(L)`$ reads for each requested vote. No independence between requests on one grid was used.

Let $`U_e,U_a`$ be the respective maxima of these two means over individual grid truths. They exist by finiteness and obey these bounds. Use independent streams across grids. If either proposed second-list total exceeds its cap

```math
\lceil n(U_e+b)\rceil,\qquad \lceil n(U_a+1)\rceil ,
```

send an ordinary default report and ask no second list. This decision uses only first replies. At fixed slack each grid's proposed costs are bounded. Uniformly over words their independent sums have variance $`O_\eta(n)`$ for fixed $`\xi`$. Chebyshev bounds the probability of exceeding either cap by $`\eta/32`$ for all sufficiently large $n$. The overall deterministic caps per site and per grid respectively satisfy

```math
\begin{aligned}
T/m &\le ((e-r)t+rg+4t+U_e+b+U_a+1+2/n)/b\\[0pt]
&\le L+(1+\xi)D+o(D),\\[0pt]
N/n &\le 4t+U_a+1+1/n\le 2L+2(1+\xi)D+o(D).
\end{aligned}
\qquad (12)
```

Here $N$ is the actual singleton count on any path. The additive constants in (12) are absorbed in the remainders. The order of limits is essential to this argument.

## One fixed report and existence of the limits

Use [covering after acquisition](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/construction.md#compression-and-limits). Take $`p=1/3-\eta/4`$, $`j=\lfloor mp\rfloor`$ and $`K=\lceil(m+1)2^m/\binom mj\rceil`$. Independent uniform centers miss each point with probability at most $`e^{-(m+1)}`$, so some fixed list of $K$ centers covers the binary cube at radius $j$. Since $`\log_2 K\le m(1-H_2(p))+O(\log m)`$ and $`H_2'`$ is at most two from $p$ to $1/3$, $`\lceil\log_2 K\rceil\le q`$ eventually at fixed slack.

Apply a fresh public uniform cyclic shift and independent uniform XOR mask to the private estimate. Send only the padded index of a covering center chosen by a fixed rule. The reader undoes those transformations at the requested site. Conditional on acquisition the shifted index is uniform independently of the transformed estimate. Thus the compression error is at most $p$ for every word and index. A dyadic approximation of the shift within total variation $`\eta/16`$ also suffices. A global abort uses a fixed valid index without any extra flag. Combining compression, optional rounding, uncapped acquisition and abort gives error at most $`p+\eta/16+\eta/32+\eta/32\lt1/3`$.

For any fixed slack outside the asymptotic estimates, take enough fixed repetitions on the anchor and a spanning tree that the chance of any error per grid is at most $`\eta/32`$, then use the same report. Thus all sufficiently large grid counts are feasible for either round budget. Concatenate protocols on whole grids by combining their respective first lists, then their respective second lists, with no extra feedback. The fixed reports concatenate within the joint floor and worst-path costs add. Tile by any fixed feasible count, leaving a bounded remainder in a range of feasible counts. Dividing by length and taking the infimum over tiles proves existence of the inner limits, including for the singleton cap considered separately.

With [(7)](converse.md), (9) and (12), and then $`\xi\downarrow0`$, the limiting optimal total reads per site are

```math
\frac{L-\tfrac12\log_3 L}{2c}+O(1)\quad\text{and}\quad
L+(1+o(1))D
```

in one and at most two lists respectively. The corresponding minimum singleton caps per grid have twice these expansions and are attainable concurrently to this precision.
