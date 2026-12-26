# Recovering site information from a blind record

SYNTH · `rep-dec25/cr-channel` · [partition](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

A guarantee for any *one* late partition already constrains how well the **same record** identifies the marked sites. Here is a quantitative conversion. It uses unrestricted computation and concerns a fixed blind experiment. No information inequality for an adaptive protocol is involved.

## The conversion

Let $`n\ge d\ge2k`$, $`d\mid n`$, $`k\gt8`$. The unknown support $X$ has $k$ sites, each of mass $`1/k`$. The record $Z$ has a law depending on $X$ but independent of the question, and includes all available side information. For every fixed $X$ and every fixed partition into $d$ cells of size $`n/d`$, a decoder seeing $Z$ and the partition returns one list of all union masses with maximum error at most $`0\le\varepsilon\le1/20`$, except with probability at most $`\delta`$. Randomized decoding is allowed. There is no simultaneous guarantee over different partitions.

From $Z$ alone one can select a support $`\widehat X`$ of size $k$ such that

```math
 \Pr\left(\lvert X\setminus\widehat X\rvert\gt4\varepsilon k\right)
 \le\frac{2\delta}{1-8/k}. \qquad (1)
```

If $`\varepsilon\lt1/(2k)`$, the same right side bounds the probability of **any** error. In the opposite direction $`\varepsilon k`$ exchanges suffice for all unions of all partitions at once by counting the selected sites. In particular a Hamming guarantee on binary supports of equal weight charges two bit errors per exchange. If the reported weight is not fixed one cannot automatically divide the Hamming bound by two.

### Why a distant pair seldom agrees

For two candidate supports let $`t=\lvert X\setminus X'\rvert`$. Color the $t$ sites belonging only to the first support red, and the $t$ belonging only to the second blue. Ignore the common marks. Place all sites in a uniformly random balanced partition by a random permutation into slots. Reveal the red slots. The cells they touch contain at most $`t(n/d-1)`$ remaining slots. The number $C$ of blue sites landing in those cells has conditional hypergeometric law with

```math
 \mathrm{Var}(C)\le\mu=\mathbb E C\le
 \frac{t^2(n/d-1)}{n-t}\le\frac{t^2}{d}\le\frac{t^2}{2k}.
```

The penultimate inequality uses $`t\le d`$. The union of the red cells has mass difference $`(t-C)/k`$. For a decoding list to fit both supports, this must be at most $`2\varepsilon`$.

Suppose $`t\gt4\varepsilon k`$. If $`t\le k/2`$, agreement forces $`C\gt t/2`$ while $`\mu\le t/4`$. If $`t\gt k/2`$, agreement forces $`C\ge t-k/10\ge4t/5`$ while $`\mu\le t/2`$. Also if $`t\ge1`$ and $`2\varepsilon k\lt1`$, agreement forces $`C=t`$ by integrality. In each case $`C-\mu\ge t/4`$. Chebyshev gives probability at most $`8/k`$, uniformly over the red slots. This argument holds for every proposed list, including inconsistent lists.

### Why separate success events suffice

For a realized record $z$, give every candidate $x$ the score $`F_z(x)`$ equal to the fraction of fits at tolerance $`\varepsilon`$, averaged over a uniform balanced partition and the decoder's randomization for that partition. Choose a maximizing candidate with fixed tie breaking. This specifies a decision rule on the original record. It may involve exponentially many partitions and candidates. Computation is unrestricted and the rule makes no further measurements.

Couple the two fit indicators using exactly the same partition and list. For every pair at the above distances their sum is at most one plus their product, so

```math
 F_z(x)+F_z(x')\le1+8/k.
```

The bound holds for every pair at this $z$, with no union bound on the pairs. If the maximizer is far from the truth, $`F_z(X)\le(1+8/k)/2`$. The premise for each fixed partition and blindness give $`\mathbb E_Z[1-F_Z(X)]\le\delta`$ by averaging. This proves (1). There is no need for a single event on which the decoder answers every possible partition.

At fixed success $`2/3`$, use a constant number of independent copies of the original acquisition if the converted rule must have the same success level. For each fixed partition take coordinatewise medians. A majority of good lists suffices for **all** union coordinates. For example, 61 copies give failure at most $`e^{-61/18}`$ by Hoeffding before (1), enough for $`k\ge16`$. At vanishing failure (1) already uses the original number of rows.

### Exactness boundary and failed hypotheses

* At $`\varepsilon=1/(2k)`$ leave two specified sites unmeasured. Measure the others by repeated singleton rows with the prescribed detection probability $`\theta\gt0`$. With $`\lceil3\ln(k)/\theta\rceil`$ copies per site the probability of overlooking any outside mark is at most $`k^{-2}`$. On correct outside counts the known total fixes whether zero, one or two marks remain. In the one-mark case put half the mass of one mark at each unmeasured site. Every union of every partition is within tolerance. Swapping the hidden mark leaves the full record law unchanged. Exact support therefore has worst-case failure at least one half for that record. The construction is a loss control, with no optimality claim for its row count.
* With just one **prespecified** partition even perfect cell totals may give no information on a within-cell swap. A partition-dependent record can similarly forget all such swaps in its own cells. These cases fail the shared-record premise.
* Even counting joint success over all unions is essential to the proof. The separating union is selected using both candidate supports and the realized partition. A guarantee only for one union at a time does not justify that selection.

## Consequence on the thinned-count experiment

Use the independent misses and nonadaptive row count of [precision.md](precision.md), commit `0641c08163052d3d96f398b89984d357979c4c19`, with $`n\ge d\ge2k`$ and $`d\mid n`$. For $k$ growing, abbreviate

```math
 M(a)=\frac{k\ln(a/k)}{L}+v\ln(k/u),\qquad
 u=\max(1,\varepsilon k),\qquad v=1+kp/\theta,\qquad
 L=\ln(1+k/v).
```

The following orders allow unrestricted storage. Disclosure after testing may be before or after encoding because the full record can be retained. Design coins are independent of the input. The partition may depend on the input and is fixed independently of those coins.

| Required output and nonadaptive matrix | Partition known before design | Partition revealed after testing |
|---|---|---|
| All unions, arbitrary binary design | $`\Theta(M(d))`$ | $`\Theta(M(n))`$ |
| All unions, independent fair site entries conditional on each partition | $`\Theta(M(n))`$ | $`\Theta(M(n))`$ |
| Exact site support, either design class | $`\Theta(M(n))`$ with $`u=1`$ | $`\Theta(M(n))`$ with $`u=1`$ |

**First row.** The early result is [precision.md (1)](precision.md#general-statement). The blind upper uses the singleton-cell case at tolerance $`\varepsilon`$, then counts the inferred sites in each cell. The [least-squares bound](least-squares.md) at `075e8495477734dfb1e9fc5f3c764ff7281a5aab` attains it with the fair site matrix. For the blind lower apply (1) with constant amplification. If $`\varepsilon\le1/80`$, the singleton-cell lower bound at $`4\varepsilon`$ applies directly. Replacing $u$ by at most $`4u`$ changes the order by at most a constant.

For $`1/80\lt\varepsilon\le1/20`$ the second term of $`M(n)`$ is absorbed since $`v\le k/L`$. The converted estimate makes at most $`k/5`$ exchanges on success. For uniform supports the ball bound of [precision.md](precision.md#two-lower-bounds) now gives

```math
 \ln\binom nk-\ln V\ge
 k\ln(2n/k)-(k/5)\ln(25e^2n/k)-O(\ln k)
 =\Omega(k\ln(n/k)).
```

Indeed the coefficient at $`n=2k`$ is $`\ln4-\ln(50e^2)/5\gt0`$ and the slope in $`\ln(n/k)`$ is $`4/5`$. Fano's inequality and the same hypergeometric row information bound as in that note give the result.

**Second row.** Given a partition and support, the joint law of the fair site matrix and outcomes is invariant to disclosure timing. If the early decoder uses design coins beyond the matrix, draw those coins from their conditional law given matrix and partition. This requires no knowledge of the support because the coins generated the matrix before outcomes. Thus the early guarantee transfers to a blind record. Merely specifying each entry's fair marginal would not suffice. In the early construction all columns in a cell agree in every row, preserving fair marginals but changing the joint law.

**Third row.** A single fixed announced partition for every support gives the lower bound. The estimator can ignore it for the upper bound. All upper bounds achieve vanishing failure uniformly. A purely average guarantee over a prior relating the partition to the input would require separate analysis.

This argument extends the [MIX bit-column comparison](../cr-early/thinning.md#one-hidden-partition-already-requires-this-information) at `f811b73867047803d167a13f3fec04392fc4fefd` beyond the specific layout. The common-list argument is related to the [sprint disagreement diagnostic](../../../../observation-loss.md) at `58fdf69a36fe885529cd5c96aa0ea8a9b906d58e`. Here the average is over decoder questions at one fixed record, and the failure guarantee is for each support. The [2017 approximate Hamming converse](https://arxiv.org/pdf/1710.06766v1#page=16) concerns the site task. The conversion supplies the missing comparison with a decoder asked for one partition.

## Checks

[Agreement.lean](Agreement.lean) checks the finite variance inequality, the two-score comparison and its integration against the record law. It assumes the displayed gap, variance, score and pointwise inequalities where used. The hypergeometric model, combinatorial reductions and asymptotic row counts are hand arguments. All three lemmas use only `propext`, `Classical.choice` and `Quot.sound` in the [pinned environment](precision.md#earlier-method-and-verification).

[agreement.py](agreement.py) checks 25,900 unlabelled partitions for the three small layouts and 2,248 rational tail bounds, including the single-exchange boundary. It also checks the hidden-pair control. From the repository root run

```sh
python3 -B "$ticket/agreement.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Agreement.lean")
```
