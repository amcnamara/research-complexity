# Later comparisons outside the review pin

## Retaining just the successful side

The [supervisor's composition result (1)–(2)](https://github.com/amcnamara/research-complexity/blob/7dad13720eedd71d7d4ab074553834a98587141e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/outer-functions.md) and the [grouped result (8)–(11)](outer.md) overlap. Count the implication once. The supervisor gives the sharper estimate. Let $W$ be a list of false inputs dominating all false inputs, $D$ a list of true inputs below all true inputs in the sense that every true input dominates some member, and $`|W|,|D|\lt 2^h`$. Then

```math
S_0(f)\le\max\{c+2^d,\ h(2c+1)-1\}.
\qquad (12)
```

In particular, take all maximal zeros and minimal ones. Each side has fewer than $`2^n`$ words, so $`h\le n`$ suffices. In the absence of paired errors, work with just these two lists in (11). Every time a side shrinks its size at least halves. When that side becomes empty, at most $h$ tests acting on it have been retained. If the false side empties, AND those column tests. If the true side empties, OR those row tests. Their one-sided guarantees apply everywhere, and positivity extends coverage from the listed words to the whole side. Nothing on the other list needs to be built.

[Winner.lean](Winner.lean) uses the supervisor's [pinned list theorem](https://github.com/amcnamara/research-complexity/blob/7dad13720eedd71d7d4ab074553834a98587141e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/OuterFunctions.lean) with [the costed circuits](Interval.lean). Its `winner` proves (12) under the grouped identities (9), the proof hypotheses, the two list bounds and their coverage. It pays for the chosen tests, the final binary gates and the other possible branch, taking the maximum over alternative circuits. [The supplementary runner](winner.py) reads the pinned source with `git show`. This integration is separate from [the earlier grouped proof](Outer.lean).

## Ordered images with unspecified middle answers

The [SYNTH band presentation](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#the-band-description) uses ordinary verifiers in the middle layers. For an alternating composition there is a direct implication even if no such verifiers are supplied. This observation concerns a separate hypothesis. The short-proof result keeps its full intersection condition.

Let $g$ be (3), or the full array before restriction. Suppose a positive map $E$ to $m$ labels and two positive circuits $L,H$ on the labels each cost at most $c$. Suppose $`0\le k\le k+w\lt m`$. On actual images only, assume

```math
\begin{aligned}
|E(X)|\le k &\ \Longrightarrow\ L(E(X))=g(X),\\[0pt]
|E(X)|\ge k+w+1 &\ \Longrightarrow\ H(E(X))=g(X),\\[0pt]
E(X)\subseteq E(Y) &\ \Longrightarrow\ g(X)\le g(Y).
\end{aligned}
\qquad (13)
```

There may be no information about other label words. No condition on complexity of the middle answers is needed. Then

```math
S_0(f)\le\max\{2c+2m^2+1,\ c+2^w\}.
\qquad (14)
```

Indeed, use the two positive tests on the raw input given by

```math
L(E(X))\lor[|E(X)|\ge k+1],\qquad
H(E(X))\land[|E(X)|\ge k+w+1] .
```

These are the two flags in the [band conversion](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs). Each threshold uses at most $`2m^2`$ gates by computing every prefix threshold from the previous threshold and the conjunction of the next bit with the previous lower threshold. The first test accepts all ones and the second rejects all zeros. Run the two restrictions in [the proof of (4)](interval.md#restriction-and-the-two-tests). On an error at each step, the lower word has weight at least $`k+1`$ and the upper word at most $`k+w`$. Thus at most $`w-1`$ coordinates can change. In (6), take precisely the outside patterns attained by true inputs. By (13) no such pattern can be contained in a false pattern in this interval. The same subset cost gives (14). The choices are nonuniform. For a general outer function satisfying (9), the same proof of (12) works with $`2c`$ in the test cost replaced by $`2c+2m^2+1`$ and $d$ in the table cost replaced by $w$.

## A control on removing all middle information

For (13) alone the exponential dependence on width can be necessary. Take three independent $n$-bit words and a parameter $`2\le j\le n`$. Let $f$ ignore all but the first $j$ bits. Output just these raw bits in each block, with $`m=3j`$, $`k=0`$, $`w=3j-1`$, and exterior circuits constant zero and one respectively. Any nonconstant increasing $f$ on the retained bits gives (13).

For large $j$ some such $f$ requires more than $`s=\lfloor 2^{j/2}\rfloor`$ positive gates. Choose its values freely at weight $`\lfloor j/2\rfloor`$, putting zero below and one above. There are at least $`2^{2^j/(j+1)}`$ choices since the largest layer has at least the average size. Positive circuits of size at most $s$ have at most

```math
(j+s+2)\big(2(j+s+2)^2\big)^s
```

descriptions in a topological order padded with unused gates, including a choice of output. The binary logarithm of this count is $`O(js)=o(2^j/(j+1))`$. Pinning dummy inputs preserves the lower bound. Thus $`j=\omega(\log n)`$ already permits superpolynomial cost in the raw length and exterior price. This control gives no cheap one-NOT source, no verifiers and no cheap short-proof presentation. It concerns the extra freedom in (13) only.
