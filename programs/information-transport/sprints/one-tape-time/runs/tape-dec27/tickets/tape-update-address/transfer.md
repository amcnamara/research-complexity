# Which short suffixes would cost edits for circuit membership?

The [description bound](address.md#erasing-the-distances) applies to **every** set of exact answers on a common preparation. What matters is how many cheap positives a short, sound list can contain. Here are two sufficient conditions, a failed transfer on the previous positive law, and a ceiling for the argument using only the number of available lists.

## Accepted alternatives at an address

Let $`m=2^d`$ and use a fixed map from pairs $`i,z`$ of $d$ bits each to suffixes of length $`\ell`$, chosen **before** drawing $A$. For each preparation let $Y$ be its set of accepted pairs. Allow it to depend arbitrarily on $A$, subject to exact decision for the intended residual. We no longer insist that all planted queries are accepted, nor that any address determines its legal reply. Put

```math
\alpha_A(Y)=\Pr_i[(i,A[i])\in Y],\qquad
\rho(Y)=\Pr_{i,z}[(i,z)\in Y]
```

with uniform indices and independent uniform comparison strings. For fixed $`M,\ell,e`$, with probability at least

```math
1-2^{L_M(\ell,e)}\exp(-2t^2m)
\qquad (t\gt0)
```

over the uniform array, simultaneously for every preparation,

```math
\Pr_i[(i,A[i])\in Y\ \text{and}\ E_p(i,A[i])\gt e]
\ \ge\ \alpha_A(Y)-\rho(Y)-t .
\qquad (1)
```

Here the work is measured on the mapped suffix. For each possible decoded list of pairs $D$, its planted fraction is an average of $m$ independent indicators with mean $`\rho(D)`$. For an indicator $X$ the logarithm of $`\mathbb E\exp(s(X-\mathbb EX))`$ has value and derivative zero at zero, and second derivative the variance of a tilted indicator, at most $`1/4`$. Multiplication and Markov's inequality at $`s=4t`$ give the stated upper tail. Union over descriptions. For a realized preparation its list satisfies $`D\subseteq Y`$, so $`\alpha_A(D)\le\rho(D)+t\le\rho(Y)+t`$. Subtract this from the planted acceptance rate. No independence of $Y$ from $A$ is needed.

For example take $`\ell=O(d)`$, $`e=\lfloor 2^{d/(2c)}\rfloor`$, $`t=2^{-d/8}`$ and $`c=6Q+2`$ as in the main result. The exceptional probability tends to zero since $`L_M(\ell,e)=O_M(2^{d/2})`$. Accepting every planted pair while rejecting a constant fraction of uniform pairs already forces a constant slow fraction on the planted law. If the accepted density tends to zero the slow fraction tends to one. A prefix-dependent choice of the query encoding would require its own accounting. For a fixed finite menu chosen before the array, multiply the exception bound by the menu size.

## A sufficient condition without a prescribed array layout

For each prefix $P$ at distance $`\ell`$ from the end let $`Y_P`$ be its **full** set of YES suffixes. At these fixed lengths put

```math
\mathcal F=\{Y_P:P\text{ a prefix}\},\qquad h=\log_2|\mathcal F|.
```

Let $v$ be the largest size of a set $U$ of suffixes shattered by $`\mathcal F`$. This means every subset of $U$ occurs as $`Y_P\cap U`$. Fix one realizing prefix per subset in advance. For a subset $B$ let $W(B)$ be the largest number of YES queries in $U$ costing at most $e$ changes on any one exact preparation for that prefix, or zero if none exists. Then for a uniform subset $B$ and any positive integer $r$,

```math
h\le(\ell+1)v,\qquad
\Pr_B[W(B)\ge r]\le 2^{L_M(\ell,e)-r}.
\qquad (2)
```

The first inequality is the elementary [Sauer bound](https://www.cs.columbia.edu/~djhsu/coms4995-s20/lectures/sauer-notes.pdf#page=1). Indeed split the family according to the presence of one point, deleting that point from the sets. The original size is the sum of the sizes of the union and intersection of the two families. A set shattered by the union remains shattered, and one shattered by the intersection can also include the deleted point. By induction from the empty ground set, the number of shattered sets is at least the family size. Encode each shattered set by at most $v$ sorted elements with a padding symbol, using $`\ell+1`$ bits per slot. For the probability bound, restrict each decoded list to $U$. Any fixed restriction of size at least $r$ must be contained in $B$, an event of probability at most $`2^{-r}`$. Union over lists. In fact every prefix realizing that labeling is covered at once.

For small-circuit membership at threshold $S$, it would therefore suffice to exhibit, at **one** cut with $`\ell=O(\log S)`$, at least $`2^{S^\gamma}`$ distinct full residuals for any fixed $`\gamma\gt0`$. Choose $`e=\lfloor S^{\gamma/(2c)}\rfloor`$ and $`r=\lceil S^{3\gamma/4}\rceil`$. Then $`L_M(\ell,e)=O_M(S^{\gamma/2})`$ and $`r=o(v)`$. With probability tending to one the label set has at least $`v/3`$ elements by the same indicator bound. Sample a uniform element of this label set after selecting the prefix. For every exact preparation almost every such accepted query costs more than $e$ changes. Empty label sets can be resampled. This source is defined independently of the machine, with only one query and one answer. No efficient sampling claim is needed.

**First missing implication.** We have no such residual count at a short cut for the actual threshold, and no planted acceptance gap in (1) there. Large counts of extendible prefixes, distinct residuals at an earlier cut with a long suffix, or many choices of the same circuit witness do not give this fact.

## Closing off short cuts of the long-row example

Use [the original long-row law](../tape-update/motion.md#a-prefix-and-its-possible-continuations) at `e734494c45afdea9f450269a8e95bd4110ac87fe`. Here $`N=2^n`$ is the truth-table length, $`S\ge n^2`$ is integral, $`S\log S=o(N)`$, inputs are in increasing binary address order and logs are binary. The circuit basis consists of binary AND and OR, unary NOT, free inputs and output wire, unlimited fan-out and either convention for constants. Recall

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,& H&=\lceil\log L\rceil,& R&=2^{\lceil\log(1024SH)\rceil},\\[0pt]
w&=2^{3H},& u&=L-6H,& D&=w\lfloor S(L-10H)/w\rfloor .
\end{aligned}
```

Call the number of rows $`b=\lfloor D/R\rfloor`$ here. The first $D$ bits are arbitrary, the last $k$ rows of length $R$ are any choices from the $b$ complete payload rows with repetitions, and the gap is zero. Take $`1\le k\le\min(SH/(64L),N/(2R))`$.

**Claim.** For every such sample and every $`1\le\ell\le 3SH`$, for all sufficiently large $n$, the residual at the cut before the final $`\ell`$ bits is the **entire cube**. The same prefix with any replacement suffix is still YES at the original threshold.

In the original construction, the $w$ low-column indicators are grouped into sets of size at most $u$ with all subset ORs available for each group. Keep this circuit. In addition, generate all indicators for the last $`a=\lceil\ell/w\rceil`$ aligned words of $w$ consecutive truth-table positions each, using the high address bits. A common high test and branching on the remaining low bits of this word index cost $`O(n+a)`$ gates by rounding $a$ up to a power of two. In the first such word hardwire the unchanged leading bits from the given sample. Hardwire the replacement on the remaining positions. For each word OR one selected subset wire per column group. Mask with its word indicator and combine, multiplexing this fresh answer against the old circuit outside these words. The new cost is bounded by

```math
a\lceil w/u\rceil+O(n+a)
\ \le\ \ell/u+O(w/u+n+a)
\ \le\ 3SH/u+o(SH/L).
```

Indeed $`w=\Theta(L^3)`$, $`n\le\sqrt S`$ and $`a\le 1+3SH/w`$. The old cost is at most

```math
D/u+6k+o(SH/L)
\ \le\ S-4SH/u+6SH/(64L)+o(SH/L).
```

For the first inequality the remaining terms are at most $`\lceil w/u\rceil 2^u+O(n+w+R/w+D/w+b+1)=o(SH/L)`$ as in the linked packing. The combined cost is below $S$. This proves the claim for **every** address and comparison string that could be placed in such a suffix. With free prefix preparation a single control state can simply drain and accept. This costs zero edits there.

More generally a prefix with **any** completion having $`C(n+\ell)`$ spare gates, for a sufficiently large absolute $C$, permits arbitrary replacement by the elementary indicator construction on the last $`\ell`$ individual positions. Thus a nonempty proper residual needs all its YES completions close to the threshold. The stronger bound above reuses the packed circuit's existing wires.

At the earlier cut with $`kR`$ bits still unread, the [separate long-row control](../tape-update-edits/rows.md) at `55dd54e551b75595d32627ed0d1d930d08428832` uses $`O(kb\log b)`$ fresh edits on all sampled continuations of a typical payload, with arbitrary exact fallback off the shortcut. It can consume different bands of an incoming row at successive records and allow an enlarged set of YES completions. The row index is hidden, the suffix is long and the rule accepts many alternatives. The present address query has only $`2d`$ bits and rules out every incorrect reply. The [CHECK verdict](../tape-check-suffix/review.md) at `62e6fa176bf3bf2739bbb1c297d37994e877b299` covers only the original sampled YES and suffix movement statement. Its deterministic agreement is on the same view before the next request. All new arguments here remain candidates.

## How far pure list counting can go

Consider a method that uses only the numerical upper bound $`2^{L_M(\ell,e)}`$ on the number of different lists and soundness of each list for its residual. Once $`L_M(\ell,e)\ge h`$, one can **assign** each residual its full YES list and satisfy those numerical constraints with no slow positives anywhere. Realizing that assignment by a machine is an additional demand.

At a fixed cut the residual count is at most the YES catalogue size plus one for the empty set. A gate list gives the [catalogue bound](../../../../../../BASELINE.md#separate-ceiling-for-a-counting-argument) $`h=O(S\log S)`$. Therefore this method with (5) from [the description bound](address.md) alone cannot force an edit budget larger than order $`(S\log S)^{1/c}`$ at one cut. Indeed the displayed polynomial there is at least a fixed positive multiple of $`(\ell+e+1)^c`$. Even for the exact array language realized as distinct residuals one would need $`h\ge d2^d`$ to represent all arrays with a common query map.

The next structural test is whether the number of distinct nontrivial residuals at $`\ell=O(\log S)`$ can be large on prefixes having no completion with patching slack. This could force an extra physical cost on one short suffix. An improvement of the total-time exponent would also need a way to charge work on one trajectory beyond the single-cut ceiling. We have neither implication.

## Checks

Run `python3 -B counts.py` in this directory. The [finite replay](counts.py) exhausts all 65,536 masks of accepted address and candidate pairs on 256 arrays with $`d=2`$. It checks the indicator tail at every attainable positive deviation and the exact consistency probability on all 625 partial functions. It also checks the shattered-set counts for all 65,535 nonempty families on four points. These tests pass.

For the patch, the replay checks 240 integer parameter and replacement-length cases, including both sides of a word boundary and the full $`3SH`$. It uses an illustrative factor of 100 on the linear overhead terms, with the [earlier arithmetic replay](../tape-update-edits/samples.py) as a reference. All fit. This is a numerical check on the displayed costs. It does not test minimum circuit size, certify all asymptotic constants or establish the missing residual counts.
