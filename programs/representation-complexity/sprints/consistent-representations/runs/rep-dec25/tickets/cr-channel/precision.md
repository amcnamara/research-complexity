# When exact cell counts cost as much as exact support

SYNTH · `rep-dec25/cr-channel` · [partition](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Decision for MIX.** In the nonadaptive model of [Li, Sangwan, Li and Mazumdar v2, §2, (3)](https://arxiv.org/pdf/2601.11797v2#page=5), take $`n=k^2`$ sites, $`d=2k`$ balanced cells, $`k=5\cdot 2^b`$ as in the [MIX comparison](../cr-early/thinning.md) at `f811b73867047803d167a13f3fec04392fc4fefd`. At fixed positive detection and miss probabilities, with a freely designed binary matrix, the early cost is

```math
\Theta\left(k\ln\frac{k}{\max(1,\varepsilon k)}\right),
\qquad 0\le\varepsilon\le 1/20 .
```

The blind cost stays $`\Theta(k\ln k)`$. Thus even **exact cell counts** erase the order saving at fixed noise. Knowing the cells helps at fixed positive tolerance, or more generally if $`\ln(1/\varepsilon)=o(\ln k)`$. Polynomially shrinking tolerance already costs the full order. No requirement to tell two sites in the same cell apart is needed for the lower bound.

## General statement

Use the external count model without the oscillator or its site cap. There are $k$ marked sites and $d$ known nonempty cells, $`d\ge2k`$. Put mass $`1/k`$ on each marked site. For each support and partition require one answer list, correct within $`\varepsilon`$ simultaneously on all cell unions with probability at least $`2/3`$. No consistency or nonnegativity constraint is imposed on the list. The design may know the partition. It consists of $m$ nonadaptive binary rows, fixed in number, with arbitrary randomness independent of the support for a fixed partition. Conditional on the matrix and support, rows return independent counts $`Y\sim\mathrm{Bin}(S,\theta)`$, where $S$ is the number of included marks, $`\theta=1-p`$ is known and $`0\lt p\lt1`$. Every observation costs one row. Storage and computation are unrestricted.

Write

```math
u=\max(1,\varepsilon k),\qquad
v=1+kp/\theta,\qquad L=\ln(1+k/v).
```

For $`k\to\infty`$, uniformly in $`0\le\varepsilon\le1/20`$ and $p$, the necessary and sufficient number of rows has order

```math
M(d,k,\varepsilon,p)=
\frac{k\ln(d/k)}{L} + v\ln(k/u). \qquad (1)
```

The order in (1) uses the two row inequalities from the pinned MIX calculation below. The lower bound permits different columns for sites in the same cell. The upper bound uses independent fair entries **per cell** and achieves vanishing failure uniformly in the input. With singleton cells, zero tolerance and $`d=n`$, this is exact support recovery on the original independent fair design. The lower bound holds even for average error on a uniform support in that case. For $`k\le n^{1-\delta}`$ with $`\delta\gt0`$ fixed, $`v\le k/L`$ and $`\ln k=O_\delta(\ln(n/k))`$, so the second term is absorbed. For $`n=2k`$ and fixed $p$ the second term dominates. The latter is outside the fixed-power sparsity regime on [p. 1 of Li et al.](https://arxiv.org/pdf/2601.11797v2#page=1).

## Two lower bounds

Fix the partition and a single site per cell. Use only supports on these sites. For histograms $x,x'$ in counts of total $k$, the largest absolute union discrepancy is $`\|x-x'\|_1/(2k)`$ by taking all coordinates with a positive difference. Choosing a candidate nearest the decoded list in maximum error puts it within $`2\varepsilon`$ of the truth on success, even if the list was inconsistent.

**Many possible supports.** Use the uniform $k$-subset of the $d$ chosen sites. For each row the occupancy is hypergeometric after conditioning on the design and has variance at most its mean. Invoke [MIX's row bound (1)](../cr-early/thinning.md#a-row-bound-without-a-lower-occupancy-assumption). It gives $`O(L)`$ nats per row with no occupancy restriction. Given the support, the independent noise in each row allows summing these bounds by entropy subadditivity. A successful nearest candidate has at most $`k/10`$ exchanges. The size $V$ of such a ball satisfies

```math
V\le\sum_{j\le k/10}\binom{k}{j}\binom{d-k}{j}
\le (k+1)(100 e^2 d/k)^{k/10}.
```

Indeed the binomial product is at most $`(e^2kd/j^2)^j`$ for positive $j$, increasing up to this endpoint. Also $`\binom dk\ge(d/(2k))^k\binom{2k}k\ge(2d/k)^k/(2k+1)`$. The log ratio is $`\Omega(k\ln(d/k))`$ even at $`d=2k`$. Conditioning on success or failure bounds the required information below by two thirds of this log ratio minus $`\ln2`$. This yields the first term.

**Few possible deletions.** Let $`r=\max(1,\lceil8\varepsilon k\rceil)`$. Start with $`k+r`$ designated marked sites in distinct cells. Make $r$ disjoint blocks of $`B=\lfloor(k+r)/r\rfloor`$ of these sites, leaving any remainder fixed. Uniformly and independently delete one site per block. Now exactly $k$ sites are marked. For large $k$ we have $`r\le k/2`$, $`B\ge3`$, $`B-1\asymp k/r`$ and $`\ln B\asymp\ln(k/u)`$ since $`u\le r\le9u`$ and $`k/u\ge20`$.

Write $U$ for the vector of deletion indices. Hamming distance between two such words divided by $k$ is exactly maximum union discrepancy. The closest word after successful decoding has at most $`2\varepsilon k\le r/4`$ errors. Thus the expected error fraction is at most $`1/2`$. By the per-coordinate Fano bound and concavity the information required is at least

```math
r\big(\ln B-\ln 2-\tfrac12\ln(B-1)\big)
=\Omega(r\ln B).
```

The bracket is positive already at three and its ratio to $`\ln B`$ tends to one half. For the average-error singleton claim, first apply a uniform random permutation to all sites and give it to the decoder. The true support is now uniform. The same error calculation applies on average with permutation and design as side information independent of $U$.

### Charging a single row, even if it can be empty

Condition on the design and any permutation. Since the deletion indices are independent, the chain rule and conditioning of entropy give

```math
 I(U;Y)\le\sum_j I(U_j;Y\mid U_{-j}).
```

Here $Y$ denotes one row outcome. Let $`a_j`$ be the number of that row's sites in block $j$, $`H_j`$ the indicator of hitting the deleted site, and $R$ the number of surviving marked sites in the row including any fixed ones. Restoring just deletion $j$ gives $`S_j=R+H_j`$, determined by $`U_{-j}`$. If $`a_j=0`$, the summand vanishes. Otherwise $`S_j\ge a_j\ge1`$. Take the reference count law with that deletion undone. A hit has probability $`a_j/B`$. When the deletion is outside the row, the observation has the reference law. For $`s\ge1`$,

```math
 \frac{\Pr(\mathrm{Bin}(s-1,\theta)=y)}{\Pr(\mathrm{Bin}(s,\theta)=y)}
   =\frac{s-y}{sp},\qquad 0\le y\le s.
```

Under the reference the ratio has mean one and variance $`\theta/(sp)`$. Relative entropy is bounded above by this variance using $`\ln x\le x-1`$. The information is at most the expected divergence to any common reference, so

```math
 I(U;Y)\le\frac{\theta}{p}\,T,\qquad
 T=\sum_{j:a_j\gt0}\frac{a_j}{B}\,\mathbb E\frac1{R+H_j}
 =\mathbb E\frac{\sum_j H_j}{R+1}. \qquad (2)
```

The equality uses independence of $`H_j`$ from $`R+H_j`$. To bound $T$, split each $`a_j`$ into surviving and deleted contributions. For every outcome,

```math
 \sum_{j:a_j\gt0}\frac{a_j}{R+H_j}
 \le 1+\frac{\sum_j H_j}{R+1}.
```

The survivor numerators sum to at most $R$ and vanish when $`R=0`$. Every deleted unit has denominator $`R+1`$. Taking expectations gives $`BT\le1+T`$, hence

```math
 I(U;Y)\le \frac{\theta}{p(B-1)}. \qquad (3)
```

Summing over independent observations conditional on $U$ and the design, then comparing to the required information, gives $`\Omega((kp/\theta)\ln(k/u))`$ rows. The remaining $`\ln(k/u)`$ in (1) is absorbed by the first term because $`L\le\ln(1+k)`$.

**Controls.** Adding an unknown mark against an unmarked reference reverses the divergence. The top count has positive probability only under the larger law, making that divergence infinite. Independence also matters. Use one tested position per block, no fixed sites and a single common deletion index in every block. If all tested positions have that same label, $`\mathbb E[\sum_j H_j/(R+1)]=r/B`$, which exceeds $`1/(B-1)`$ already at $`r=4,B=3`$. The leave-one-out identity in (2) has failed. No statement about acquisition with feedback is needed or implied.

## Matching upper bound

Use independent fair masks of whole cells and the finite set of feasible histograms. For a rival $x'$ put $`w=x'-x`$, $`t=\|w\|_1/2`$, $`s=|\{j:w_j\ne0\}|`$. Only $`t\gt\varepsilon k`$ matters, hence $`t\ge u`$. Here $`s\le2t\le2k`$. By [MIX's affinity bounds (2)](../cr-early/thinning.md#what-one-random-row-separates), the probability that this rival beats or ties the truth in likelihood is at most $`\exp(-cm F)`$ for an absolute $`c\gt0`$, where

```math
 F=\max\{\min(1,t/v),\ \ln(1+s/v)\}. \qquad (4)
```

Indeed $`\sum_j w_j^2\ge2t`$ by integrality. This step prices representations statistically and permits exhaustive estimation. The following counting argument also works if the bound holds on intersection with a **single** event of probability tending to one, shared by all rivals for the same truth.

1. For $`t\le v`$, count the positive and negative differences as two multisets of size $t$ over $d$ cells. Their log count is at most $`C t\ln(ed/t)`$. Dividing by $`t/v`$ gives at most $`C v\ln(ed/u)=O(M)`$, using $`v\le k/L`$.
2. For $`t\gt v`$, we have $`z=k/v\gt1`$. At fixed $s$, choose changed cells, signs, and positive magnitudes with sum at most $`2k`$. There are at most $`\binom ds 2^s\binom{2k}s`$ possibilities, with log count at most $`C s\ln(ed/s)`$.
   * For $`s\ge\sqrt{kv}`$, the exponent in (4) is at least $`L/2`$ since $`(1+\sqrt z)^2\ge1+z`$. The log count is at most $`C'k\ln(ed/k)`$.
   * For $`s\lt\sqrt{kv}`$, use the unit exponent. The log count is at most $`C k(\ln(ed/k)+\tfrac12\ln z)/\sqrt z=O(M)`$ since $`(1+\ln z)\ln(1+z)/\sqrt z`$ is bounded on $`z\ge1`$.

In each group the displayed log-count majorant, with constants chosen at least one, is at least $`\ln k`$. Thus a sufficiently large absolute multiple of $M$ leaves failure at most $`k^{-3}`$ per group by the union bound. There are at most $`3k`$ groups. The reported histogram divided by $k$ gives all unions simultaneously.

## Consequences of the loss choice

On the opening family, disclosure after a blind design requires $`\Omega(k\ln k/L)`$ already at tolerance $`1/20`$ by the [bit-column bound](../cr-early/thinning.md#one-hidden-partition-already-requires-this-information). Exact support recovery matches this for every smaller tolerance by (1) with $`d=n=k^2`$ and singleton cells. With early disclosure and a flexible design, (1) instead uses $`d=2k`$. Their ratio, early divided by blind, has order

```math
 \frac1{\ln k}+\frac{vL}{k}\frac{\ln(k/u)}{\ln k}. \qquad (5)
```

At exact cell accuracy and fixed $p$ this is of constant order. If $`p\to0`$ it tends to zero even at exact cell accuracy, since $`vL/k=\ln(1+z)/z`$ with $`z\to\infty`$. Neither effect changes the original requirement to recover **sites**. For that requirement one can fix the same announced partition for every support, or ignore it entirely. The fixed i.i.d. fair **site** design also removes a timing advantage at any of these losses because its conditional law is the same for every partition.

## Earlier method and verification

[Scarlett and Cevher, NeurIPS 2017, Theorem 2 (10) and Appendix C.4](https://arxiv.org/pdf/1710.06766v1#page=14) already reveal all but one negative with all positives still hidden for their Gaussian example. With two labels their conditioning choice leaves $`k+1`$ sites and one unknown deletion. The exact one-block lower bound here is an evaluation of that method for a thinned count. Their [Theorem 4 (71)](https://arxiv.org/pdf/1710.06766v1#page=16) gives the related approximate Hamming framework. The block argument above controls the actual union loss, evaluates the conditional information with other deletions present, and avoids charging all sites for the Hamming ball. These are deductions for this comparison. No claim of priority or independent verdict on the MIX input lemmas.

[Deletion.lean](Deletion.lean) checks the survivor split and the finite averaging bound $`T\le1/(B-1)`$ given the indicated independence identities, with division by zero interpreted as zero for empty terms. The likelihood comparison, choice of priors, entropy bounds, counting and application to the experiment are hand arguments. [deletion.py](deletion.py) checks exact likelihood ratios and variances in 120 cases, 1,311 row profiles up to symmetry, 40 cases with a nonempty row but no survivors, the dependent control, and all 64 unions on 81 pairs of deletion words. It also compares actual information in 144 cases using floating logarithms.

Replay from the repository root with the sibling Mathlib checkout built at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for both lemmas.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-channel
python3 -B "$ticket/deletion.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Deletion.lean")
```
