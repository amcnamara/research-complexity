# A joint price for template selection and signed calls

The [previous bound](../neg-band/advice.md) treats polynomially many calls and $`\log d=o(\log n)`$ for $d+1$ layers. Even its restriction to a slowly growing subband blocks polynomial menus for a universal simulator. Here we count **how many descriptions one template can serve**, allow unequal costs across the menu, and separate the tested width from the cutoff of the examples. In particular the same distribution of descriptions can witness the obstruction at every growing central width.

## Model and conclusions

Use the [signed-call model](../neg-band/barrier.md). A template is a monotone DAG with arbitrary fan-out and depth, free target-independent monotone maps, and $q$ sites calling the supplied circuit. A site plugs one pair of wires per variable into the two-sign circuit, with all occurrences of a signed literal using the same wire. It gets both output signs and may use earlier answers in its wiring. Count each site once. A compiler may inspect the entire description and select any entry in a common menu. The selection must apply to **all** data inputs on the band. No other target dependence is allowed except through the calls. Write $h$ for the binary logarithm of menu size. All logarithms below are binary.

Use even $n$, $`1\le K\le n^J`$ for any fixed $J$, and $`a=n/2`$. At each of $K$ addresses put an independent uniform $a$-set $X$. With a public cutoff parameter $B$, the address tests

```math
f_X(Z)=[|Z|\ge a+B+1]\lor[X\subseteq Z].
```

For $m$ addresses in total use $`s=\lceil\log m\rceil`$ pairs of selector bits coding the address by one bit per pair set to one. Below selector weight $s$ return zero, above it one. At weight $s$ return zero on unused selectors and the chosen test on valid ones. This is a total monotone function on $`N=n+2s`$ bits of binary gate size $`O(n^2+m(n+s))`$ by sharing the thresholds. The band begins at $`N/2=a+s`$. At each valid selector the data weights are exactly those starting at $a$. We use the common signed guard below on these descriptions.

* **Tradeoff.** For $`m=K`$ and $`1\le d=B\le n/1024`$, exact simulation on $d+1$ layers requires

```math
\frac{h+1}{K}+2\log(q+1)\ \ge\ d\log(n/d)-3d-\log 6. \qquad (1)
```

Here $q$ is a common upper bound. One can replace $h$ by the entropy of the selected template and $`\log(q+1)`$ by the mean of the corresponding log cost. In particular for polynomial $q$, $`d\to\infty`$ and $d=o(n)$ the leading lower bound on bits is $`(1-o(1))Kd\log(n/d)`$. With $B=\min(d,\lfloor n/1024\rfloor)$ the joint cost $`h/K+\log(q+1)`$ is $`\Omega(d\log(n/d))`$ throughout $`1\le d\le n/4`$ by restricting to the first $B+1$ layers.

* **Fixed collection.** Use $m=2K$ addresses with $K$ sets at each of the two cutoffs $`\lfloor\sqrt n\rfloor`$ and $`\lfloor n/1024\rfloor`$. For every polynomial call bound and **every** diverging $`1\le d\le n/4`$, one template serves at most a $`2^{-\Omega(Kd\log(n/d))}`$ fraction of this same distribution. Thus even expected prefix-free selection length is $`\Omega(Kd\log(n/d))`$. Even for $K=1$ and arbitrarily slow divergence, the number of wirings must be superpolynomial. A still wider band contains this test up to $`\lfloor n/4\rfloor`$.

All estimates are for sufficiently large $n$. The compiler knows the cutoffs for free. The examples already have small monotone circuits with full access to their internal computation.

## One address with a separate cutoff

Fix the other addresses, allowing baselines with $`H(Z)=[|Z|\ge a+B+1]`$ alone. Use the guard on the **whole** supplied circuit. For positive and negative rails $p,r$, the positive sign is

```math
Q_f(p,r)=\left(\bigvee_i p_i r_i\right)\lor
\left(\left(\bigwedge_i(p_i\lor r_i)\right)\land f(p)\right).
```

The other sign is $`1-Q_f(1-r,1-p)`$. Both signs are monotone in their wires, and independent of the target off exact pairs. The guard has linear overhead. A first drop between ordered inputs under different targets therefore comes from identical exact rails at some site. Indeed earlier replies preserve order, and if either query there were inexact one could compare both using the other target. Ordered exact tuples coincide. For a larger target on the lower input, only the positive sign can drop.

Fix $`1\le d\le B\le n/1024`$. Call a set $X$ good for this template at this address if it accepts $X$ and rejects every $`(a+d)`$-set $Y$ with $`1\le |X\setminus Y|\le 2B`$ there. Put

```math
M_j=\binom{a+j}a,\quad
V_B=\sum_{i=0}^B\binom a i^2,\quad
\eta_t=q\binom B t(d/a)^t.
```

For any $`1\le t\le d`$ with $`\eta_t\le1/2`$ the good fraction is bounded by

```math
p_0=(q+1)M_B/V_B+2q M_{t-1}/M_d
\ \le\ (q+1)(8B/n)^B+2q(2d/n)^{d-t+1}. \qquad (2)
```

Here is the counting argument to keep track of the changed parameters.

1. Distance between equal-sized sets is the number of elements in one and missing in the other. Call a good set sparse if its ball of radius $2B$ contains at most $`(q+1)M_B`$ good sets. The balls of radius $B$ about sparse good sets have multiplicity at most $`(q+1)M_B`$ by the triangle inequality. This gives the first term.
2. For every other good $X$, every $`(a+d)`$-superset $Y$ must reject on the **baseline** at this address. Its fixed baseline trace can see a first reply change for at most $`qM_B`$ hidden sets, by counting sets contained in each exact query of data weight at most $a+B$. There are at most $`M_d\le M_B`$ sets inside $Y$. Some good neighbor of $X$ within distance $2B$ escapes both lists. It has $Y$ as a rejection test and reproduces the baseline trace there.
3. Compare acceptance on $X$ with baseline rejection on $Y$. The first drop needs a common query at this address with $`X\subseteq Z`$, $`|Z|\le a+B`$. For each lower trace the chance that **any** such site has $`|Y\cap Z|\ge a+t`$ for a uniform $Y$ extending $X$ is at most $`\eta_t`$. Choose $t$ of at most $B$ extra positions and use sampling without replacement. For a smaller intersection, fix $Y$ instead. Each site of its baseline trace then covers at most $`M_{t-1}`$ possible $X$ in the intersection out of $M_d$ neighbors. Count all incident pairs with both marginals uniform and use $`1-\eta_t\ge1/2`$. No conditioning on earlier successful sites enters this count.

For the last inequality of (2) use $`V_B\ge(a/B)^{2B}`$, $`M_B\le(e(a+B)/B)^B`$ with $e$ the base of natural logarithms, and the product of $`d-t+1`$ ratios at most $`d/a`$.

## A product estimate without assuming independent traces

Write $p$ for **any** one-address upper bound valid for arbitrary fixed values at the other addresses, including baselines, increased to at least $`2^{-n/32}`$ and capped at one. For $`q+1\le 2^{n/16}`$, the probability that a fixed template passes the local tests at all $K$ addresses is at most

```math
2p^K. \qquad (3)
```

Other fixed auxiliary addresses are allowed. The improvement over splitting into many or few cross hits is to pay for the exposed addresses **and** multiply the bounds at all remaining addresses in the same event.

Let $L$ bound the number of tests per address. For rejections one chooses at most $2B$ deletions and at most $3B$ insertions, so

```math
L\le1+\left(\sum_{j\le3B}\binom n j\right)^2\le 2^{n/8},\qquad
\delta=\frac{M_B}{\binom n a}\le 2^{-7n/8}.
```

The estimates follow from $`\binom n j\le(en/j)^j`$ for positive $j$ and $`\binom n a\ge2^n/(n+1)`$. For fixed rails a fresh uniform set at a given address changes a baseline answer with probability at most $`\delta`$.

Run all local tests. Mark $`i\to j`$ for $`i\ne j`$ among the $K$ addresses if any query in the tests at $i$ differs in reply from replacing address $j$ by its baseline **at that query**. Each query can hit at most one destination. Suppose that the set $R$ of destinations has size $r$. For each destination choose one witnessing source. Let $U$ be the union of $R$ and these sources, with $`|U|\le 2r`$.

* In the tests at selected sources, replace all addresses outside $U$ by baselines. This preserves their traces because no first change is possible. Thus the selected hits can be witnessed using just the sets in $U$.
* In the tests at each $`i\notin U`$ replace all addresses outside $`U\cup\{i\}`$ by baselines. This too preserves those traces. For fixed sets in $U$, passing these modified tests costs probability at most $`p^{K-|U|}`$ by independence. We impose only these necessary conditions, **without conditioning on the actual arrow pattern**.

For positive $r$ a cut of $U$ has $`u=\lceil r/4\rceil`$ or more selected arrows from left to right by averaging. Guess such a cut. Expose the left sets, and run the modified left source tests in fixed order. There are at most $`P=KL(q+1)`$ query positions, padding if needed. Guess the positions of the first hits on the first $u$ distinct right destinations. Use baselines for unexposed sets. At a guessed position require a query to a fresh right address and reveal its set, insisting that the reply changes there. Retain the set. At every other position do **not** verify that the baseline was correct. The guessed simulation therefore leaves each next undisclosed set uniform and independent until it is revealed. On the intended event correct guesses reproduce every actual query through the last discovery by induction. Thus the probability of the necessary hit event on $U$ is at most $`(P\delta)^u\le 2^{-nr/8}`$, since $`P\delta\le2^{-n/2}`$ for polynomial $K$.

There are at most $`(4K^2)^r`$ choices of destinations, sources and cut. At $r=0$ all tests reduce to the independent versions. Summing over the rest gives at most

```math
p^K\left(1+\sum_{r=1}^K
 \left(4K^2\,2^{-n/8}p^{-2}\right)^r\right)\le 2p^K.
```

The floor on $p$ makes the ratio at most one half for large $n$. The argument allows cycles, a single source probing every other address and arbitrary sharing between call sites.

## Deductions

For $B=d$ set $`x=2d/n`$ and take the smallest positive integer $t$ with $`(q+1)2^d x^t\le1/2`$. If $`t\le d`$, (2) applies, and minimality gives $`x^{1-t}\lt2(q+1)2^d`$. Hence the good fraction is at most

```math
p_* = 6(q+1)^2(8d/n)^d.
```

When $`t\gt d`$ or $`q+1\gt2^{n/16}`$ this bound exceeds one. It always exceeds $`2^{-n/32}`$ because $`d\log(n/(8d))\le 7n/1024`$ on the stated range. Consequently a template serves at most $`2p_*^K`$ of the descriptions, with no restriction on $q$. Union over the menu gives (1). More generally, if the selected entry is $W$, then $`\Pr[W=w]\le 2p_*(q_w)^K`$ since selection implies success. Average negative log probabilities to obtain the entropy version. Expected prefix-free bit length dominates entropy. This remains a charge on one shared choice even if consulted at every gate.

For the fixed two-cutoff collection condition on all the sets in the unused cohort. If $`d\le\lfloor\sqrt n\rfloor`$ take $`B=\lfloor\sqrt n\rfloor`$. Otherwise take $`B=\lfloor n/1024\rfloor`$ and replace the tested difference by $`d'=\min(d,B)`$. In the first case put $d'=d$. In either case take $`t=\lceil d'/2\rceil`$. Then $`\eta_t\le q(4eB/n)^t`$, which vanishes for every polynomial $q$ because in the first case $d'$ diverges and in the second it is at least of order $`\sqrt n`$. Both terms of (2) are $`2^{-\Omega(d'\log(n/d'))}`$. For the first term use that $`u\log(n/(8u))`$ increases up to $n/1024$ and for the second use $`d'-t+1\ge d'/2`$. When $d$ exceeds the second cutoff, $`d'\log(n/d')=\Theta(n)`$. Apply (3) and remove the conditioning. The hidden sets, cutoffs and distribution did not move with the width.
