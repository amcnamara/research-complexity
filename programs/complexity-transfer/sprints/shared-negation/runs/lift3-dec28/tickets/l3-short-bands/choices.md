# Forced choices at physical OR gates

Use [the active path test and notation](obstruction.md) at `fefb8c24e73b83066f3f20d0670864713de975d1`. Here is a consequence for actual gates that needs **no** list assumption. The logarithms are to base two. Fix the polynomial exponent $`b\ge1`$ in advance. There is one distribution of legal positives working simultaneously for all correct monotone DAGs of size $`s\le P^b`$ on the band. Every sampled input has the same weight $a$. Randomness is only in this analysis. All required circuit answers remain exact.

## Gate statistic

Fix an arbitrary table naming one preferred predecessor at each physical OR. At a positive input traverse backwards from the output. Keep both inputs at an AND. At an OR keep its preferred input if true, otherwise keep the other one. A shared gate reached several times is processed once. Ignore cones containing no path variable. Count the reached ORs where the preferred input is **false**. Let $N$ count all physical ORs with a path variable in their input cone, including the unreached ones.

For any portfolio of $K$ such tables, allow the **best** table after seeing the entire input and any additional information. Write $Z$ for the minimum count. For $`0\le j\le N`$,

```math
 \Pr[Z\le j]\le K\left(\sum_{i=0}^j\binom N i\right)
 \max\left\{P^{-2d},\frac{\binom{g-1}d}{\binom p d}\right\}. \qquad (6)
```

Thus if $`d\to\infty`$ with $`d=o(\ell)`$ and $`\log K=o(d\ell)`$, then for every fixed $`\eta\in(0,1)`$ the probability of $`Z\le (1-\eta)d/b`$ is $`2^{-\Omega_\eta(d\ell)}`$. Use $`N\le P^b`$, $`\sum_{i=0}^j\binom N i\le(N+1)^j`$ and (4), capping $j$ at $N$ if necessary. For example at the literal cap this requires more than $`(1-\eta)(w-1)/8`$ distinct forced choices with high probability. At size $`P^{1+o(1)}`$ it requires more than $`(1-\eta)(w-1)`$ by the same calculation. A single table already tests the actual DAG. The statistic depends on the traversal rule. We do not assert that every possible proof follows that rule on ties.

## One law for every implementation

Use the same $`\gamma C\ge b+4`$ in the choice of the auxiliary graph. There is a nonempty $`R_0\subseteq R`$ such that any monotone data circuit of size at most $`P^b`$ rejecting $Q$ accepts at most a $`P^{-2d}`$ fraction of $`R_0`$. Indeed, while a circuit accepts more than this fraction of the uncovered rows, keep it and remove those rows. If this continued for $`\lceil(m+1)P^{2d}\rceil`$ steps the number remaining would be at most $`2^m\exp(-(m+1))\lt1`$. Covering all rows at any earlier step is equally impossible. OR the chosen circuits to contradict the $`2^{\gamma t}`$ lower bound, since $`\lceil(m+1)P^{2d}\rceil(P^b+1)\le 2^{\gamma t}`$ eventually. Take the remaining rows. This is a finite existence argument.

Draw $x$ uniformly from $`R_0`$ and independently draw $D$ uniformly among the $d$-subsets of $Y$. Keep the spare off. Fix **any** set $`U\subseteq Y`$. For a successful joint erasure with $`|D\cap U|\ge u`$, uniformly for all the circuits, we have

```math
 \Pr[A(x,U)=1,\ |D\cap U|\ge u]\le
 \max\left\{P^{-2d},
 \frac{\binom{g-1}u\binom{p-u}{d-u}}{\binom p d}\right\}. \qquad (7)
```

For a large $U$, the fixed data circuit is sound on $Q$ and the first bound applies. For a small $U$ count the requests as in (5). Hence (7) bounds the probability of **any particular** returned set for any successful selection rule, including a randomized one. With $`u=d`$ this bounds each atom of the distribution of the projected support of any chosen accepting proof by $`2^{-d(\ell-O(\log_2\ell))}`$.

For a given table and a specified set of deviations, the projected support is determined. Follow the table except at the named gates. Stop at any cone free of path variables, since its internal choices contribute no path literals. This reconstruction uses no data bits and no deletion indices. The support complement must avoid every required path literal and contain $D$. Apply (7) and a union bound. This proves (6) without multiplying counts for fan-out or unfolding a tree. It also rules out concentrating almost all probability on a polynomial dictionary of projected supports.

## Sharpness on the restricted comparison

On exactly the two data classes $R,Q$ in the band let $`T_{i,j}`$ test that among the first $i$ path positions at most $j$ are missing. Use $`T_{0,j}=1`$ for nonnegative $j$, $`T_{i,-1}=0`$ and the gates

```math
 T_{i,j}=(y_i\wedge T_{i-1,j})\vee T_{i-1,j-1},
 \qquad 0\le j\le d+1 .
```

Let $B$ be the OR of the path ANDs. With spare $z$ output

```math
 T_{p,d}\ \vee\ (z\wedge T_{p,d+1}\wedge B).
```

This computes exactly the [restricted test](obstruction.md#where-an-inference-to-gate-cost-fails), because the first case guarantees an intact path. It costs at most $`2p(d+2)+p+2`$ physical binary gates. Prefer the first input of the final OR and the displayed first term at every table OR. On every sampled positive the traversal stays in $`T_{p,d}`$, with remaining allowance equal to the actual remaining deletions. It is forced to take the second term exactly at those $d$ positions. This realizes $`Z=d`$ for this single table at size $`P^{1+o(1)}`$. The proof test and (6) already hold on the restricted comparison. This matching implementation fails on other required data words as shown in the earlier control. A lower bound for the full decision would have to use further constraints on those same gates.
