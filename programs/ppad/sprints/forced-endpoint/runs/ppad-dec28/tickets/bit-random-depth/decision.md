# Randomized depth after two joint uses

**Candidate for lift and promise.** At success $2/3$ per input the earlier deterministic witness needs only $`\Theta(m)`$ adaptive map-bit probes for **either the colour or the full unique endpoint**. One shared seed of $`\log_2\log_2 m+O(1)`$ fair bits is necessary and sufficient for that order. This conclusion holds on a larger class defined by the remaining dependencies after two deletions. At constant seed support the $`\Theta(m\log m)`$ bound survives. With unrestricted coins the worst case over **all** binary descriptions at joint cap two remains open between these orders.

Keep the [source and endpoint conventions](../../../../../../CONTROL.md). An observation chooses a map, an output index and any vertex, including inconsistent auxiliary coordinates. Charge one bit of the resulting output. The public information includes the arities and ordered truth tables. The named coordinates within a record are distinct. Count every listed input, even an ignored one, toward the joint use cap. Randomness is input-independent, input-specific setup probes count, and depth is the maximum over inputs and tapes. Computation is free. The printed size at public width is $`N=2m(6+2\ell)`$ for $`\ell=\lceil\log_2(m+1)\rceil`$.

## What replaces the deterministic proof

I authored the earlier query work through [bit-binary-uses](../bit-binary-uses/decision.md) at `cf15e77f64cc51babab082a306d1ecd6664875d9`. I already knew its two independent data masks give one-sided error at most $1/4$ for the colour with $2n$ bit probes. Before new comparisons at 09:06 UTC on 29 December 2026 I predicted a different distribution might keep the logarithmic factor by hiding a sparse triangle among indistinguishable inactive rows. My competing explanation was that repeated tests could eliminate false candidates at linear cost. I subsequently predicted a seed-support threshold, a cubic dependence in the exponent for whole probes and invariance of the randomized bounds under permuting the layout.

In the [clock construction](../bit-binary-uses/maps.md), $`n=256\cdot2^{4k}`$, $m=16n-1$, $L=2k+1$ and $`C=L(L+1)(L+2)/3`$. There are $`2C-3L-2+9n`$ named inputs. One path has length $2k+1$ and a red sink. Changing the tap in one guard gives a path of length $k+1$ and a blue sink. All other vertices are isolated. Take the largest fitting scale and add public zeros for arbitrary large widths. Since consecutive values of $n$ have ratio 16, this keeps $`n=\Theta(m)`$ and $`k=\Theta(\ell)`$.

The new [bit bounds](bits.md) and [whole bounds](whole.md) were first deposited at `b8d126a056bfdb298339b2183aba01ea064e2032`. For positive per-input error $`\varepsilon\le1/3`$, $`A=\log_2(1/\varepsilon)`$ and at most $R$ possible seeds, the sharp orders on this family are

```math
\begin{aligned}
Q_{\mathrm{bit}}\ \text{or}\ Q_{\mathrm{full}}\quad\text{by map bits}
 &=\Theta\!\left(\min\left\{nk,\ n+\frac{nk}{1+\varepsilon R}+A\right\}\right),\\[0pt]
Q_{\mathrm{bit}}\quad\text{by whole observations}
 &=\Theta\!\left(\min\left\{k,\ 1+\frac{k}{1+\varepsilon R}+A^{1/3}\right\}\right),\\[0pt]
Q_{\mathrm{bit}}\ \text{or}\ Q_{\mathrm{full}}\quad\text{by printed bits}
 &=\Theta(n).
\end{aligned}
```

For unlimited coins omit the fractions. The zero-error costs are the deterministic orders $`\Theta(nk)`$, $`\Theta(k)`$ and $`\Theta(n)`$ respectively. A whole observation gives both maps on a single word. Reading one map at a time changes the order by at most a factor of two. The whole-colour upper bound does not recover the full word.

* A **fixed distribution** puts half its mass on a long instance and the other half on a uniformly chosen single changed guard. Any tree of depth $q$ has average error at least $`\max\{0,1-q/n\}/2`$ with either map-bit or printed-bit observations. This applies after averaging over arbitrary tapes. With few tapes, taking the weighted majority on the same heaviest seeds on every input converts the tree back to an exact one. A separate amplification and counting argument handles small error.
* A random trial classifies a tap conclusively with probability $1/2$. Capping the total trials across records saves the logarithmic factor even when the required output is the entire vertex. A public list of trial sequences chosen once for all legal inputs permits a single uniform seed. For whole probes, marks propagate from any detected ancestor to the last signal. A second [fixed distribution](whole.md#the-fixed-distribution) hides the last $t$ layers and gives every $t$-probe tree average error at least $`2^{-62t^3}`$ for $`1\le t\le k/6`$. The placement used in counting collisions may depend on the transcript. The distribution of placements does not.
* [Permute all coordinates except the first](relabel.md) and reveal no key. The same two randomized semantic formulas survive, since the two types of XOR are separated by the public zero tables. Printed access then costs between $`\Omega(m)`$ and $`O(m\log\log m)`$ by a prefix count. For the original layout, the known digit of weight $8n$ in each guard already gives an exact AND of $n$ printed bits for the colour. It takes $n-1$ binary gates.

## A structural obstruction beyond this family

Start with all positions. At each round keep a position only if **both** its successor and its predecessor record have an essential input among the previous positions. Write $`U_r`$ for the set remaining after $r$ rounds. The [two-sided path argument](peeling.md) shows that outside $`U_r`$ all words on the path except possibly the first and last $r$ words agree. It also prices identifying the sets with private wiring. A trial that separates two essential inputs gives later access to an arbitrary membership test of either input for one output probe.

For $`|U_r|\le u`$, the resulting full-answer upper bound by map bits is

```math
O\!\left(\min\left\{m\ell,\ mr+u\ell+\frac{m\ell}{1+\varepsilon R}+A\right\}\right).
```

Thus the clock map-bit formula is sharp throughout the class with $`|U_2|\le m/\ell`$, using $m,\ell$ for $n,k$. This is a worst case over that class, which contains the clock examples. It does not require publicly recognizable signal and pool types. A hypothetical constant-error lower bound of order $`m\ell`$ with unlimited coins needs a linear number of survivors after a positive constant times $\ell$ rounds on some examples. On those examples, at an intermediate round only $`O(m/\ell)`$ surviving outputs can have two inputs in the previous set. This constrains where a different distribution could work.

## The full class and path length

Here are the worst-case ranges for success at least $2/3$ with unlimited coins, public tables, joint cap two and a unique answer. An interval records the proved lower and upper bounds. A printed test reads one bit of one record.

| Domain | Map bits for either output | Whole for colour | Whole for full answer | Printed bits for either output |
|---|---:|---:|---:|---:|
| Clock, original layout | $`\Theta(m)`$ | $`\Theta(1)`$ | $`\Omega(1)`$ to $`O(\log(k+1))`$ | $`\Theta(m)`$ |
| All descriptions with $`\lvert U_2\rvert\le m/\ell`$ | $`\Theta(m)`$ | $`\Omega(1)`$ to $`O(\ell)`$ | $`\Omega(1)`$ to $`O(\ell)`$ | $`\Theta(N)`$ |
| Full class | $`\Omega(m)`$ to $`O(m\ell)`$ | $`\Omega(1)`$ to $`O(\ell)`$ | $`\Omega(1)`$ to $`O(\ell)`$ | $`\Theta(N)`$ |
| Full class, fixed path bound $h\ge2$ | $`\Theta(m)`$ | $`\Theta(1)`$ | $`\Theta(1)`$ | $`\Theta(N)`$ |

The clock full-answer whole bound uses [resampling on the public first set](peeling.md#a-separate-whole-observation-bound) since $`|U_2|=O(k^3)`$. The general upper bounds follow by the [deterministic list](../bit-binary-uses/depth.md#scaling-and-other-observations) or by reading the entire print.

For the **one-position distribution** use the [single-use construction](../bit-bounded-unary/wires.md) and [aligned names](../bit-bounded-unary/costs.md#printed-names) at `731db365827c149f2fdf31544c79d83bf3826cdd`. At width $6s$ for a power of two $s$, use unary tables inside the binary format, fixing all extra fields. Every position has a constant in at least one direction. There is an intact red instance with a two-edge path. Each of $`s-1`$ predecessor records has $`\log_2(2s)`$ separate digits whose single change sends it from an even to an unused odd address and yields a one-edge blue path. Both have one other endpoint, the same public tables and no extra edges. Pad the largest fitting $s$ with zeros. Give the intact instance mass $1/2$ and otherwise choose one changed digit uniformly. Apply the same missed-record argument as for guards with $`(s-1)\log_2(2s)`$ printed positions, giving $`\Omega(N)`$. For map bits take just one such digit per record, giving $`\Omega(m)`$. Opposite colours with identical public information need at least one whole observation.

Separately, for a known upper bound $`h\ge2`$ on the length of the source path, following proposals and checking mutuality gives $`O(m\min\{h,\ell\})`$ map bits and $`O(\min\{h,\ell\})`$ whole probes after taking the better deterministic bound. For positive error and finite $R$, applying the heaviest-seeds argument to the [exact path tradeoff](../bit-binary-uses/decision.md#how-short-a-path-suffices) also gives

```math
\Omega\!\left(m+\frac{m\min\{h,\ell\}}{1+\varepsilon R}\right)
```

map bits, and the same order divided by $m$ as a whole lower bound. This leaves a gap for growing $h$ and many seeds. For $h=1$ the full answer is public from $S(0)$.

All upper bounds using the source sink apply with extra agreeing endpoints. A promise allowing both unique and multiple answers retains the unique lower examples. Requiring **strictly multiple** answers excludes them. A full answer gives the colour on the common-colour promise. No converse is assumed and no cost is imposed for deciding whether a mixed input satisfies the promise.

## Prior work and verification

* Lalonde, Mande and de Wolf, [FSTTCS 2023, Theorems 5 and 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol284-fsttcs2023/LIPIcs.FSTTCS.2023.32/LIPIcs.FSTTCS.2023.32.pdf#page=4), also [v2, 18 October 2023, Theorems 1.5 and 1.6](https://arxiv.org/pdf/2107.11806v2#page=4), compare [Newman's theorem](https://doi.org/10.1016/0020-0190(91)90157-D) with a multiplicative error version. The latter converts public to private coins with error $`(1+\delta)\varepsilon`$ and additive communication $`\log_2(6n/(\varepsilon\delta^2))`$. Compare their sampling proof on pages 7–8. Here one decision tree has no index transmission. We fix the support size in advance and count failures of whole trial sequences against the allowed inputs. A matching lower bound uses the deterministic depth of this particular promise.
* Bshouty and Costa, [v1, 21 June 2017, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6), give the folklore universal-set bound. See also [ALT](https://doi.org/10.1007/978-3-319-46379-7_8) and [TCS](https://doi.org/10.1016/j.tcs.2017.12.032). A list for learning local tables gives the deterministic ceiling. The middle-of-path restriction changes which tables need to be learned.
* Liao, Sotiraki and Zampetakis, [v1, 8 December 2026, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11), give PPAD completeness for exact search at some fixed locality. That result does not specify randomized adaptive depth for one common bit at joint use two.

On 29 December 2026 I checked program, history and paper searches for randomized adaptive probes, forced endpoints and private pointers, academic titles for decision trees, permutations, pointer chasing, connectivity and randomness, current primary pages and both citation directions. The local history index warned it was stale. S2AG CS dated 10 November 2026 filters both endpoints to the CS subset, limits citing papers to 2020 onward and abstracts to 2018 onward. The July 2026 Crossref links and arXiv release 316 through 25 December have different coverage. The equality preprint and arXiv DOI gave the same three citing records and 19 references. The FSTTCS DOI did not resolve locally. Newman's DOI gave 88 citing records and no retained references. I used the restatement for its guarantee. The junta preprint and ALT DOI gave nine citing records and no retained references. The TCS DOI had no match. The December preprint and its arXiv DOI lacked local S2AG coverage. I did not reconcile all journal editions or later versions. **Priority remains open.**

[Verification](coverage.md) separates eight Lean modules, finite synthetic checks and the remaining hand deductions. No independent review credit is claimed.

## Decision for lift

The fixed distributions and the sharp two-deletion theorem justify returning the control. They rule out obtaining a maximal bounded-error lower bound from this deterministic family, even after hiding the layout. They do not rule out a different family. The distinct next test is whether the surviving set can stay linear for logarithmically many rounds **and** conceal a colour change at constant error. Test arbitrary single-name membership queries after the paid separation step. A surviving set by itself is insufficient evidence since it can consist of copies unrelated to the answer.

For the unrestricted problem an additional implication is missing. One would need to turn every polynomial-time separator of the explicit promised descriptions into a query procedure below a proved lower bound on the same inputs. The printed AND already computes the original hard family with shared gates, and mixed descriptions remain free. Neither a Boolean circuit lower bound nor a class separation follows.
