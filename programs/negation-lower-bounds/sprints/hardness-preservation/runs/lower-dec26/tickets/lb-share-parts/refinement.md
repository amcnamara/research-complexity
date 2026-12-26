# The cost of breaking ties

Use [the notation of (18)–(20)](extremes.md) for the $D$ large classes. Here all sizes are $`N=\lfloor Q/D\rfloor`$. Remove fewer than $D$ remaining positions for the moment and use $`M=DN`$ in place of $Q$, still $`\Theta(w^2)`$, and $h$ in place of $s$. The proofs there work unchanged on these classes. Take the symmetric score with the following additional comparisons, in lexicographically increasing order,
```math
U(x)=\left(T(x),\ \max_i x_i,\ x_{(1)},\ldots,x_{(D)}\right),\qquad
x_{(1)}\ge\cdots\ge x_{(D)} .
```
A larger score favors rejection. Every component is nondecreasing under addition of one missing edge, and the score is defined on the same ordered set at all ranks. The use of **both** the maximum and minimum before the other counts is important.

**Claim.** For an upper quantile of this score with mean $`e^{-B}\le p\le1-e^{-B}`$, write $`a=\min(p,1-p)`$. The drift still satisfies (18) with an absolute constant. The upward rounding error improves to
```math
O_D\big((B/w)^{(D-1)/2}\big)a . \qquad (24)
```
Here $D$ is arbitrarily large but fixed, and the drift bound holds for $w$ sufficiently large depending on $D$.

## 1. Two bounds on ties

Fix a threshold score $u$ in the support at the given layer. Write $k$ for its first entry and $b$ for its second. For the atom $`T=k,\ \max_i X_i=b`$, its minimum is also fixed at $`k-b`$. For either strict tail $`A=\{T\gt k\}`$ or $`A=\{T\lt k\}`$,
```math
\Pr(T=k,\ \max_i X_i=b)\le C_D(B/w)\Pr(A)+e^{-3B}. \qquad (25)
```
For the smaller atom $`U=u`$,
```math
\Pr(U=u)\le C_D(B/w)^{(D-1)/2}\Pr(A)+e^{-3B}. \qquad (26)
```

As in (20), discard $`R\gt K\sqrt B`$ at cost below $`e^{-3B}`$. Put $`l_0=\lfloor\sqrt{(h/D)/B}\rfloor`$. Moving $`O_D(l_0)`$ units in total between cells changes each remaining mass by a factor between two positive constants depending only on $D$. This follows by multiplying the unit ratios in (20). There is ample room in every coordinate.

To prove (25) for the upper tail choose distinct maximum and minimum indices $i,j$ at each source by a fixed tie rule, and a different third index $r$ determined by them. Move $v$ units from $j$ and $z$ units from $r$ into $i$, where $`1\le z\lt v\le l_0`$. The new maximum is unique at $i$, the new minimum is unique at $j$ and $T$ increases by $z$. The old extrema are known, so the new minimum determines $v$ and the new maximum determines $z$ given $v$. Thus all the images over all sources and parameters are distinct. For the lower tail move $v$ into $i$ and $z$ into $r$, both taken from $j$. Now $T$ decreases by $z$, the extrema are unique since $`v\gt z`$, and the inverse uses the new maximum first. Summing masses proves (25).

For (26), the sorted tuple determines at most $`D!`$ possible source vectors. For **each** source choose a maximum index. Move independently from each other index between one and $`l_0`$ units into this maximum. The maximum increases by the sum moved, the minimum drops by at most the largest amount, and $`D\ge3`$. This gives $`l_0^{D-1}`$ distinct targets with strictly larger $T$ per source. Use the factor $`D!`$ to allow overlaps. Reverse the operation from a minimum into every other index for the lower tail. This proves (26). Since the two strict tails have probabilities at most $p$ and $`1-p`$ respectively, (26) proves (24).

## 2. Drift under the refined order

Let $f$ be the old fractional upper quantile at threshold $u$. Couple the two layers by adding one missing edge, writing $p'$ for the new expectation of the **same** function. Its value can increase only in the following ways.

* $T$ increases by one, with old value $`k-1`$ or $k$.
* $T$ stays fixed at $k$ and the maximum stays fixed at $b$. Indeed if $T$ does not increase neither extreme can change.

For a forward bound, the second case costs at most $`C_D (B/w)p+e^{-3B}`$ by (25). In the first case the conditional probability of a change of $T$ is at most $`4b_+/D`$ given the old counts, as in (20). For the old atom at $k$ its strict upper tail has probability at most $p$. For the atom at $`k-1`$ that probability is at most
```math
p+C\sqrt{D/w}\Phi(p)+e^{-3B}\le 2p ,
```
using (20) at $k$ and $`p\ge e^{-B}`$. Apply (20) to both old atoms. Since $`\Phi(\min(2p,1))\le2\Phi(p)`$, this gives
```math
p'-p\le C'\Phi(p)/\sqrt{wD}+C_D(B/w)p+O(e^{-3B}).
```

For a reverse bound, use the **new** counts. The strict lower tail at $k$ has probability at most $`1-p'\le1-p`$. The lower tail at $`k+1`$ costs at most $`2(1-p)`$ by (20). Removal changes $T$ only with conditional probability at most $`4b_-/D`$ on the good range, and (25) applies to the unchanged pair at the new counts too. Thus the same bound holds with $`1-p`$ in place of $p$. All discarded errors are negligible. In the smaller bound $`C_D B/w=o(1/\sqrt{wD})`$ for every fixed $D$. This proves (18) with an absolute constant even after refinement. The distinction between the constants in drift and rounding allows the number of classes to be chosen once.
