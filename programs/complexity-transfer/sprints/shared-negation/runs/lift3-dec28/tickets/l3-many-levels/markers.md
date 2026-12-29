# Positive chain height does not control horizontal alternation

Keep the [fixed grid and exact closure model](paths.md#fixed-comparison). In the notation of [the sampled decision](sampling.md) at `d88dcfce1ead87f2a75bb1e864f09623f7651761` there is one scalar with all thresholds produced in $`O(P^2)`$ positive gates such that

```math
 H=\Theta(P/\ell),\quad M=\Theta(P^2/\ell),\quad
 V=\Omega(P),\quad F=F_0 .
```

The horizontal lower bound holds separately at every rank through $D-2$. This tests the inference from height alone. It leaves open what follows from height **and** a fractional drop in $F$.

## Giving incomparable inputs different labels

Choose one crossing edge for conflicts. Away from its two endpoint groups, choose $2m$ other distinct groups containing an internal edge, with $`m=\lceil\ell\rceil`$. This is possible since $`D+1\le v/1200`$ eventually, the four-regular graph has $2v$ edges and every group has bounded order. Pick such an internal edge in each chosen group. At one end designate one tuple port with just that address bit one. Pair the designated ports arbitrarily into $m$ pairs. Set $`N=2^m`$.

Let $C$ require the all-zero tuple at every vertex, an AND of cost $v-1$. A negative always fails. Define a scalar $T$.

1. If a pair has both bits set, use $2N+2$.
2. Otherwise if a pair has neither bit set, use zero.
3. Otherwise the one chosen bit per pair gives an integer $`0\le i\lt N`$ in binary. Use $2i+2+C$.

This is monotone. The third-case patterns are incomparable except for equality. Produce all thresholds without complementing any bit. Build one AND of the chosen literals for each pattern. Use this as a flag at $2i+2$, and its AND with $C$ at $2i+3$. Also put an OR of the two-bit products at the highest label. Take suffix ORs. The price is $O(Nm+v)$.

Let $`a=\lceil\ell\rceil`$ and $`j=\lfloor R/a\rfloor`$. Observe $`B=(2N+3)j+T`$ as the side coordinate. Every threshold at $`(2N+3)h+t`$ with $`0\le t\le 2N+2`$ is

```math
 [j\ge h+1]\ \lor\ \big([j\ge h]\land[T\ge t]\big).
```

The rank thresholds and all these combinations together cost $`O(P^2)`$. On any inclusion chain $T$ can pass through the three cases only in order from bottom to top, with at most one further rise in the middle from $C$. Thus $`H\le \lfloor D/a\rfloor+4`$.

## Every alternating label is required

For the witnesses only, force each designated internal edge zero at both endpoints and do not use its designated port initially. Enable that single extra port freely according to the desired pattern. It cannot occur in any local boundary witness since the opposite end still requires zero. All ordinary internal addresses can be zero, independently of the crossing choices below.

For a positive use any number of zero pins on crossing incidences, leaving the rest free. For a negative keep opposite pins on the conflict edge and add any number of other zero pins. This is the [path offset column](paths.md#one-common-rank-interval) supported on the one conflict edge. The extra designated ports lie outside its endpoint groups, so they are covered. The boundary lists are precisely the indicated subcubes. All ranks through $D-2$ occur with both signs for every desired pattern, and $C$ equals the sign on these witnesses.

At a fixed rank $s$ through $D-2$, use the middle case and take the patterns in increasing order. The supplied scalar has $2N$ consecutive values starting at $`(2N+3)\lfloor s/a\rfloor+2`$. They alternate negative then positive. Every odd offset within the $T$ range is positive-only even on other words because it requires $C=1$. Thus the binary row in [the sampling test](sampling.md#a-common-set-of-sampled-endpoints) is forced to fall at least $N-1$ times there. Counting the different coarse intervals also gives the lower bound on $M$. The upper bound follows from the ranges of $j,T$.

Finally take all designated ports absent. The nested zero-pin releases realize every positive rank with $T=0$, proving the matching height bound. At each rank through $D-2$ the negative witnesses with $T=0$ give the same side value. Hence $F=F_0$. Even [the simultaneous grid decoder](../l3-grid-order/scalar.md#pay-for-the-supplied-code) costs $`O(P^7)`$ in total with the new thresholds, below $`P^8`$.

[markers.py](markers.py) checks the threshold implementation, parity implication and order on 14,108 Boolean cube edges through five pairs. The graph realization is a hand proof. [The hidden address example](../l3-redesign/selector.md) at `42219949fa059344c6b6d9fafee830307144dcf1` and [the rank-cost example](../l3-observation-height/ranks.md) at `12ee1af94749768fb59fa752c86a44fd45de9c94` motivate keeping signal range separate from comparable changes. The point here is the simultaneous forced horizontal alternation throughout the actual selector range.
