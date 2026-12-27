# A two-edge crossing changes the cost of a late answer

**Candidate for the prediction obligation.** With the same limited menu, the leading coefficient rises from $`2.786047\ldots`$ on the square to **$`4.318476\ldots`$ on the ladder**. One can get the ladder price with a single first read on each interior rung. The important distinction is how much of the word can lie beyond one uncertain crossing.

## Statement

For $`0\lt\eta\le1/20`$ put $`B=\lceil1/\eta\rceil`$, $`m=2nB`$, $`L=\log_3(1/\eta)`$. An arbitrary word occupies $n$ disjoint open ladders of two rows and $B$ columns. Each unit read gives a horizontal or vertical adjacent parity or an upper left bit with independent accuracy $`3/4`$, including repeats. On each public tape fix the first list and at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ possible second lists counting stops. The first replies select a second list. Each list is fixed before its own replies. Only the observer sees both transcripts. The reader gets public coins, one fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control and one late index. Require error at most $`1/3`$ for every word and index fixed before coins and noise. Work and descriptions are free. Let $`T(n,\eta)`$ be the minimum maximum total reads over paths.

Write $`D_3`$ for Bernoulli relative entropy to base three. There is a unique $`a\gt3`$ solving

```math
aD_3\!\left(\tfrac12+\tfrac3{4a}\,\middle\Vert\,\tfrac34\right)=\tfrac12.
```

With $`d,\lambda`$ as in [equation (2)](scale.md#setting-the-exponents), the [converse](converse.md) and [construction](construction.md) yield

```math
\lim_{n\to\infty}\frac{T(n,\eta)}m
=\frac a2 L-\frac{\log_3 L}{4d}+\frac{1-\lambda}{2d}\log_3\ln L+O(1)
\qquad (\eta\downarrow0).
```

In particular, after dividing by $`mL`$ and taking the stated limits, the answer is $`a/2\approx4.318476509`$. Here are the [matched ladder controls](comparisons.md) and the earlier [square comparison](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/return.md). Each entry is a leading coefficient in reads per site divided by $L$.

| Geometry | Fixed list | Limited menu | Unrestricted second list |
|---|---:|---:|---:|
| Open square | $`3.81884`$ | $`2.78605`$ | $1$ |
| Open ladder | $`7.63768`$ | $`4.31848`$ | $2$ |

If the index is known in advance, the ladder menu fits the [single path procedure](comparisons.md#asking-early) and its leading cost is $`2B\log_3 B`$ total reads.

## Why the square prediction changes

**A common report must support suffix votes.** Reveal true rung parities and left anchors only in a hypothetical test. The unknowns become independent signs at successive crossings. Given the first history, the expected final biases multiply along a prefix. With the differences beyond that prefix revealed, every reported answer on the remaining top row votes for the same orientation. The divergence budget of the one report limits failure on every suffix. Equations (6) and (7) convert this into a weighted average risk of order at most $`\eta^2`$ per crossing after excluding prefixes with total risk above one. A [rare empty tape](experiments.md#a-failure-of-unclipped-averaging) rules out the same conclusion for unweighted, untruncated averages.

**The menu must target rare first histories.** Equation (9) charges a shortage of first reads to second reads, information in the selected list, residual error or excluded prefixes. Each term has a controlled total. The argument allows arbitrary overlapping uses of one menu entry. The bound still holds if we constrain just the conditional entropy of the selected list under a uniform input.

**A pair of errors leaves a record on the rungs.** Fit the first replies subject to the two end rungs. In crossing order pair off horizontal mistakes. All intervening rungs of each such pair are wrong. Its observable flip cost is the negative of its true evidence score. The single rung votes make the probability bounds decay geometrically in the distance between partners. Request both edges of every sufficiently short pair with small flip cost, pad requests by shared groups and pay for every added repetition. Replace horizontal votes directly, then integrate from the left. A surviving mistake still has its original partner as a witness. This avoids needing independence between overlapping repairs.

## Decision and evidence

I wrote the [spaced-read argument](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/return.md) and the [square menu argument](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/return.md). The supervisor accepted the square forecast as matched by an author proof and requested the two-edge suffix and overlap tests. My [forecast](prediction.md) at `ed815728696d03d0cdb5c6908ce7fd11999768b5` predicted a strict increase and the interval $`[4,6]`$. Both survive. The exact constant and lower-order terms came after the forecast.

* [Thresholds](scale.md) and [lower bound](converse.md) at `ca265f72a0b6541671102f37f8601d5ddcfe879c`. [Upper bound](construction.md) at `dbda31cec6db71fb95e5358011202426ad64e5f8`. [Endpoint and early controls](comparisons.md) at `8723f670ac41bc1e828ad240309cc52943600788`.
* [Exact tests](experiments.md) and [Python replay](control.py) at `7299cd15a88864aeaaea393c705ea4d13cdca894` include a missed staggered cut, a correct substitution that moves the error, and a ten-ladder certificate at $`B=20`$. The latter uses $86$ of $89$ menu bits, a $52$-bit report, at most $20752$ reads and error below $`0.331508`$ with a uniform shift.
* [Lean verification](verification.md) at `b040d8d5057910270c8aa71c96d394e8c787b22b` checks ordered pairing and the deterministic weighted clipping step. The probability arguments, compression and asymptotics are by hand. [Source audit](sources.md) identifies earlier scalar testing, cut recovery and coding results. Priority remains open.

Return for independent review of the conditional parity product in (6), the overflow payment in (9) and the treatment of mixed moves in (13). The receiving decision is pending. A distinct further test would vary the strip height to find when long suffixes cease to set the leading price. No joint limit or complexity class consequence follows.
