# Simultaneous penalties, large reversals and pointwise success

## The same tag split defeats a stronger transfer

After obtaining the independent-pair argument I compared [SYNTH's published intermediate result at a9706a6](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#the-positive-comparison). In the notation of [the product comparison](product.md), define

```math
D(p,q)=\min(p+q,2-p-q),\qquad
b(p,q)=\frac{(p-q)_+^2}{D(p,q)}
```

with zero at zero denominator. Here $D$ takes two probabilities, unlike the weighted prices $`D_\rho`$. The cited equation (2) gives one pair on the base extremal words for which $`b\le\Lambda(1+G)`$ on **every** positive test of size $G$, with $`1/(M+1)\le\Lambda\le O(d^3/(M+1))`$. In particular this bound omits even the source charge. The cited [equation (2a)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#removing-the-dependence-between-the-two-inputs) then controls all scaled positive extra penalties simultaneously under independence. Use that result here as an additional candidate input only.

**Transfer test.** Choose the [sign partition (6)](tags.md#splitting-the-tag-set) so that it works both for the earlier optimal product pair and for this new pair. They need not coincide. Lift the new pair by the same independent choice of plus and minus tags. For all positive tests, the new rates $`p',q'`$ satisfy

```math
b(p',q')\le(1+d^{-2})\Lambda(1+G). \qquad (13)
```

Thus preserving the stronger inequality still does not suffice for any reweighting of those supports to achieve the linear bound, even with the source charge restored. The total variation requirement (10) still applies.

Here is the proof. It suffices to take $`G\lt M`$. For the two arrays of base cofactor rates let $`D_0=D(\bar p,\bar q)`$ and $`D'=D(p',q')`$. The mean of $`D(p_i,q_i)`$ is at most $`D_0`$ by concavity. Hence by Cauchy–Schwarz,

```math
\bar p-\bar q\le \sqrt{\Lambda(1+G)D_0}.
```

Each array has variance at most $`D_0`$ by bounding it by the smaller of its mean and the mean of its complement. Require both selected means to be within $`\lambda\sqrt{D_0}`$ of the corresponding full means, with $`\lambda^2=128d(G+1)/L`$ from (8). The extra failure probability in the same pairing argument is at most $`\sum_{G\ge0}4e^{-12d(G+1)}\lt1/4`$. The table still exists simultaneously with both earlier requirements.

For $`D_0 D'\gt0`$, set $`e=(p'-q')_+`$. We have $`e\le D'`$ and $`D'\ge D_0-2\lambda\sqrt{D_0}`$, so $`(\sqrt{D_0}-\sqrt{D'})_+\le 2\lambda`$. Consequently

```math
\frac e{\sqrt{D'}}
\le\frac e{\sqrt{D_0}}+2\lambda
\le\sqrt{\Lambda(1+G)}+4\lambda .
```

When either denominator vanishes the new score is zero. Since $`\lambda^2\le 2^{-17}d^{-4}\Lambda(1+G)`$, squaring proves (13). For the product score itself, the quadratic loss in (8) can really occur. Take $`v=3/2`$, $`0\lt\alpha\le1/2`$, $`h_0=v\alpha/2`$, and two equally frequent types with $`1+q=v\pm h_0`$, $`p=2q/(1+q)`$. Each has $`g=0`$. Give the higher type proportions $`(1+\alpha)/2`$ and $`(1-\alpha)/2`$ on the two sides. The new score is $`2-2(v-\alpha h_0)^2/(v^2-h_0^2)=\Theta(\alpha^2)`$. This example concerns the rate calculation.

**Difference of hypotheses.** SYNTH's [other control](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/control.md#result) separates two minima on a total truth table with no source charge. Restoring the source price closes that example by counting. Here the table labels the **support of two distributions** on a different total target. Both minima in (11) retain the source price. The restriction to that support is essential, as (12) shows.

## A low-rank law with unavoidable reversals in its own tests

The [rank condition](rank.md) applies even when a fixed library has **no** feasible penalty-two weights. Take $`T=2^k`$ with $`k\ge2`$. Use (5) with one data bit $x$ and $k$ tag pairs, so the valid answer is $x$. At valid tag $j$ with least significant bit $`t_1`$, the two tests for index $i$ give

```math
(P_i,Q_i)=
\begin{cases}
(x,0)&j=i,\\[0pt]
(t_1,1-t_1)&j\ne i.
\end{cases}
```

Restore the validity rule on both tests. Equality and inequality to a fixed index use the paired bits, so each test costs $`O(k)`$ gates. Give both tests weight $`w_i=1+i/T`$, $`0\le i\lt T`$, and put $`W=\sum_i w_i`$. The score on valid winners is $W$ and on valid losers $`W-w_j`$. On invalid words the outputs are all correct. At threshold $`W-1/2`$, replace each pair of columns on valid words by the common default pair and keep the invalid answers. Divide the rows by $`b_x`$ as in (1), with $x$ there denoting the whole input. There are only two column types and the weighted squared error is at most four. Thus rank two and $`R=4`$ suffice even with exponentially many distinct $`P_i`$.

For *any* unit-feasible reweighting of this library, the comparison within tag $i$ forces its $`P_i`$ weight $`u_i`$ to be at least one, as only it changes. Let $`U=\sum_i u_i`$. Take a least-weight $`P_i`$ among even tags and a least-weight $`P_j`$ among odd tags, so $`u_i+u_j\le2U/T`$. For winner $i$ against loser $j$ the net gap is at most $`u_i+u_j-1`$, by the unit constraint for winner $j$ against loser $i$. All $`P_l`$ with $`l\notin\{i,j\}`$ vote in reverse. Thus the penalty-two score is at most $`(4/T-1)U-1\lt0`$. The support cannot be sparsified just by reweighting. The mass on the $`P_i`$ in the displayed law is one half and no polynomial in $k$ of its atoms can capture that half.

With new tests allowed, taking the exact validity circuit and $x$ costs $`O(k)`$ outright. Even in the displayed library the threshold on one copy of each test separates. This example checks the hypothesis of (2) against the earlier conditions on masses and reversals. It gives no separation under full redesign.

## Transfer to the original three blocks

Take $`F=\bigvee_{j=1}^3 h(x_j)`$ on private blocks. Allow any law independent of the input, with at most one NOT **per draw**, mean gate cost $u$ and success at least $`2/3+\epsilon`$ on **every** input, $`0\lt\epsilon\le1/3`$. Use [CHECK's single-cofactor argument](https://github.com/amcnamara/research-complexity/blob/36d2ad575bac3a57af4e7188251b2aec0bfad6ca/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-three/independent.md#one-restriction-before-seeing-the-input). There is one common restriction and an input-independent positive law on a block of mean size at most $`u/2`$ and success at least $`1/2+\epsilon/2`$. Its weights divided by $`\epsilon`$ are unit-feasible at price at most $`(s+1+u/2)/\epsilon`$. Apply (1) to those weights or any other unit-feasible list within that price. We obtain

```math
\epsilon M\le O\left(d(1+\sqrt r+R)
\left(1+\frac{d^2}{s+1}\right)(s+1+u)\right). \qquad (14)
```

One may replace $u$ on the right by a maximum cost. No upper bound on support, lower bound on atom weights or retained signals is assumed. The rank and error hypothesis remains. Conversely the [reviewed reverse construction](https://github.com/amcnamara/research-complexity/blob/36d2ad575bac3a57af4e7188251b2aec0bfad6ca/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-three/review.md) together with [unit normalization](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#transfer-at-unit-penalty) makes the unrestricted **mean** assertion equivalent to the question about $`D_2/D_1`$. It may change the success level in that equivalence. A mean-price conversion does not impose equal maximum cost on rare atoms.

**Rare exact draw.** A [three-choice baseline](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/rounding.md#prices-to-compare) for these copies costs $`O(s+1)`$ per draw and has pointwise success at least two thirds. Replace it with the exact positive OR of three copies with probability $`3\epsilon`$. Its added contribution to the mean is at most $`3\epsilon(3M+2)`$ and it may cost $`3M+2`$ when drawn. The extracted law has at most six atoms including constants, so (14) gives linear loss at the mean with no dependence on the smallest mass. The earlier four-atom lower bound has better constants. In contrast (9) is useful on (6) only. Feeding its predictor to the reverse construction supplies no guaranteed improvement on all triples of the full cube.
