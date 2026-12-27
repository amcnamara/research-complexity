# Sharing one supplier partition between one and two late requests

Candidate for `reuse` under the [exact table contract](pairs.md). Take the full supplier domain, $`t=bh`$ as in the opening family, all ordered row pairs and $h\to\infty$. The integer entry length $`b=b(h)\ge1`$ can grow. The supplier has $p$ bits. For a single partition $`\mathcal P`$ into at most $`2^p`$ cells let

```math
X=\frac{q_1(\mathcal P)}{bh},\qquad Y=\frac{q_2(\mathcal P)}{bh},
\qquad R_h=\frac{p\ln 2}{t}\longrightarrow R.
```

Both costs are worst-case fractions of the table. The observer knows how many addresses it received. The two codes may differ, but they see the **same** first message. Equal addresses alone have cost $X$. The lower bound for $Y$ already holds with just distinct addresses because their maximum union dominates every single projection.

## Result for finite limiting rate

If $R=0$ both minima tend to one. Suppose $`0\lt R\lt\infty`$. Write

```math
x_R(w)=1-\frac Rw(1-e^{-w}),\qquad
y_R(w)=1-\frac Rw(1-e^{-w})^2,\qquad R\le w\le\infty.
```

Use the continuous value one at infinity. The attainable **upper bounds** on the two limiting costs are exactly the pairs dominating one of $`(x_R(w),y_R(w))`$. That is, a sequence with the two limsups at most the claimed bounds exists exactly in this region. Let $a$ be the unique positive solution of $`e^a=1+2a`$, approximately $1.256431$. The efficient segment runs from $w=R$ to $`w=\max\{R,a\}`$.

* Optimizing separately gives one-row limit $`e^{-R}`$ and two-row limit $`y_R(\max\{R,a\})`$. Subtract them for the optimized marginal as a fraction of $bh$.
* Requiring a one-row optimal partition to leading order forces two-row limit **at least** $`y_R(R)=2e^{-R}-e^{-2R}`$, attainable at the same time. The best marginal under that constraint is $`e^{-R}(1-e^{-R})`$.
* Below $`a/\ln2\approx1.812647`$ supplier bits per row, for positive limiting rates, the second requirement has strictly positive cost. At one bit per row the separately optimized costs are $`0.5`$ and about $`0.717706`$. Keeping the one-row optimum raises the best two-row fraction to $`0.75`$. Conversely, the smallest one-row fraction on a two-row optimal sequence is then about $`0.605366`$.

The construction buys overlap by reserving a set of indices allowed in every row of a cell. The converse shows when even a completely different partition must pay for that choice.

## Converse for every partition

Use a uniformly random bijection from the $t$ row positions to $t$ labeled copies of indices, $b$ copies of each. Forgetting copy labels gives a balanced supplier word. Some cell $F$ contains at least $`t!\,2^{-p}`$ of the bijections. Its projections $`S_u`$ may include values from unbalanced words too. Let $`d_i`$ count the rows whose projections contain index $i$ and put $`f_i=d_i/t`$. Every degree is positive. A bijection reaching this cell is a perfect matching in the incidence matrix of allowed positions versus labeled copies. Extra matchings only help the upper count.

**Degree constraint.** Apply [Brégman's permanent inequality](https://www.sciencedirect.com/science/article/pii/S0097316596927272/pdf#page=1) to the transpose, whose row sums are the $`d_i`$ repeated $b$ times. With $`L(n)=(n!)^{1/n}`$ this gives

```math
t!\,2^{-p}\le \prod_{i=1}^h L(d_i)^b,\qquad
z_i=1-\frac{L(d_i)}{L(t)},\qquad
\frac1h\sum_i -\ln(1-z_i)\le R_h. \qquad (1)
```

Here $`0\le z_i\lt1`$ since the geometric means $L(n)$ increase. Uniformly for $`1\le d\le t`$,

```math
\frac{L(d)}{L(t)}\le\frac dt+\epsilon_t,\qquad
\epsilon_t=\frac{2(1+\ln t)}t .
```

Indeed, summing log by integral comparison gives $`L(t)\ge t/e`$ and $`L(d)\le(d/e)\exp((1+\ln d)/d)`$. Use $`e^s\le1+2s`$ for $`0\le s\le1`$. This additive correction avoids a uniform large-degree assumption.

**Cost constraint.** Average over one uniform row and over two independent uniform rows in the selected cell. The probabilities of missing $i$ are $`1-f_i`$ and $`(1-f_i)^2`$. Maxima dominate both averages. The [union lower bound](pairs.md#fixed-messages-and-the-right-union) gives, with means over indices,

```math
\delta=\frac1h\sum_i z_i,\quad M=\frac1h\sum_i z_i^2,\qquad
X\ge1-\delta-\epsilon_t,\quad Y\ge1-M-2\epsilon_t . \qquad (2)
```

In the last estimate use that squaring on the unit interval is increasing and 2-Lipschitz. Sampling rows is only an averaging argument. All answers are still required.

**Two moments suffice.** By convexity in (1), $`\delta\le1-e^{-R_h}`$. For $`\delta\gt0`$, give index $i$ weight $`z_i/(h\delta)`$. The increasing convex function

```math
J(z)=\frac{-\ln(1-z)}{z}=\sum_{n\ge0}\frac{z^n}{n+1},\qquad 0\le z\lt1
```

uses the continuous value at zero. The series gives convexity by nonnegative coefficients. Weighted Jensen and (1) give $`J(M/\delta)\le R_h/\delta`$. There is a unique $`w\ge R_h`$ with $`\delta=R_h(1-e^{-w})/w`$, since $`(1-e^{-w})/w`$ decreases strictly to zero. Now $`J(1-e^{-w})=R_h/\delta`$, so

```math
M\le\delta(1-e^{-w})=\frac{R_h}w(1-e^{-w})^2 .
```

Thus every partition satisfies both lower bounds $`X\ge x_{R_h}(w)-\epsilon_t`$, $`Y\ge y_{R_h}(w)-2\epsilon_t`$ for **one and the same** $w$. When $`\delta=0`$ use infinity. If the limiting rate vanishes, $`M\le\delta\to0`$. Otherwise take a convergent subsequence of the parameters in the extended interval. This proves necessity for the claimed limsup region.

## Construction with fixed budgets

Fix finite $`w\ge R\gt0`$, put $`s=e^{-w}`$ and choose a residual alphabet of size

```math
m=\min\left\{h,\left\lfloor\frac{p\ln2-\ln(1+t\ln h)}{w b}\right\rfloor\right\}.
```

For sufficiently large $h$ this is positive and $`m/h\to R/w`$. In particular $m$ grows linearly with $h$. The rest of the alphabet will be a common set within a box. Different boxes can have different common sets.

**A public collection of lists.** On $m$ indices make $h$ lists such that every index appears in a fraction at least $s$ of the lists, every list has size at most $`(s+2\eta)m`$, and every two lists have union size at most $`(2s-s^2+3\eta)m`$, for $`\eta=\sqrt{\ln(4h^2)/(2m)}`$. To see existence use independent entries with inclusion probability $`s+\eta\lt1`$ for large $h$. Column frequencies and row densities each fail their target with probability at most $`\exp(-2m\eta^2)`$ by Hoeffding's inequality since $`h\ge m`$. The union density of two distinct list positions has mean at most $`2s-s^2+2\eta`$ with independent trials over indices, so it has the same tail bound. Repeating one list is harmless. Fewer than $`4h^2`$ tests suffice. Fix a successful collection.

**Cover the full supplier domain.** For one random box choose a uniform $m$-subset of the alphabet, identifying it with the residual alphabet in sorted order. In each row independently allow one uniform public list on this subset and every index outside it. For any fixed word $x$, let $N$ count its positions in the chosen subset, with repetitions. Conditional on the subset, coverage probability is at least $`s^N`$. Jensen's inequality yields

```math
\Pr(x\text{ covered})\ge\mathbb E s^N\ge s^{tm/h}=\exp(-wbm).
```

This uses only $`\mathbb E N=tm/h`$, valid even for constant words. With $`2^p`$ independent boxes, the probability of missing any word is at most $`h^t\exp(-2^p\exp(-wbm))\le e^{-1}`$. Fix a cover and assign each word to its first covering box. This is one deterministic supplier partition. The observer knows the box by its number, with no further header or public coins.

**Report once.** The largest projection is at most $`h-m+(s+2\eta)m`$ and the largest union at most $`h-m+(2s-s^2+3\eta)m`$. Use the [common list of tables](pairs.md#fixed-messages-and-the-right-union) for each task. It costs $b$ times the appropriate integer maximum plus at most $`\lceil\log_2(1+h\ln(1+2^b))\rceil=O(\log t)`$ bits. This is negligible compared with $bh$. The reader never needs the box number. Taking limits gives both claimed upper bounds. Sending the whole table covers the endpoint at infinity.

Finally $`x_R(w)`$ increases strictly, while maximizing $`(1-e^{-w})^2/w`$ minimizes $`y_R(w)`$. Its derivative has the sign of $`1+2w-e^w`$, giving the stated efficient segment and the strict penalty for retaining the single-row optimum below the threshold. These are communication costs with free public descriptions. The construction supplies no bound on the time or space needed to find, store or search its lists.

## Scope, sources and formal coverage

This is a hand derivation. Two established inputs are [Brégman's bound as proved by Radhakrishnan, JCTA 77 (1997), pp. 161–164](https://doi.org/10.1006/jcta.1996.2727), in the precise form used in (1), and [Hoeffding, JASA 58 (1963), Theorem 2](https://doi.org/10.1080/01621459.1963.10500830), the one-sided bound $`\exp(-2n\eta^2)`$ for the deviation of the mean of $n$ independent unit-interval variables. For the lower tail complement each variable. No conjectural external premise.

[Schwartz and Tamo, JCTA 118 (2011), p. 1762, equation (1) and preceding reduction](https://www.ece.mcmaster.ca/~schwam10/publications/MSjrnl15.pdf#page=2) already count allowed permutations by completing a coordinate support matrix and bounding its permanent. Their infinity-metric anticode imposes intervals in individual rows. Here the support is unrestricted in order, the constraint concerns unions of **two** rows, and the count uses column degrees after repeating labels. The proposed contribution is the matching tradeoff for arbitrary supplier partitions, including the cost of keeping the first partition optimal for a different number of requests. Priority and independent review remain open.

[Pairs.lean](Pairs.lean) checks `TwoLateRows.report_bound`, the injection from tables on any reachable set into fixed-length reports, and `TwoLateRows.pair_mass`, the unnormalized union-incidence inequality behind (2). To use the first theorem take the two projections' union for `U` and the actual two-index map for `pick`, fixing the cell and addresses. The second theorem bounds the sum of $`2td_i-d_i^2`$ by $`t^2 D`$. The permanent argument, moment optimization, construction, finite example and asymptotics remain outside the formalization.

Run from this directory with the repository's Lean 4.19.0 pin and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

```sh
file="$PWD/Pairs.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```
