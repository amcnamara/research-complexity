# Which external choices suffice when the remaining coins enter positively?

This refines the [one-NOT obstruction](obstruction.md) at `0343f413fdfaf6b15f92df8834a6c68264c9438f`. Take its increasing pair on three blocks and success at least $`2/3`$ on the whole pair. Let a fixed finite law $`\pi`$ on a set of branches select one circuit before seeing the data. Each circuit may use **any number** of independent positive fair inputs, with at most one NOT in the entire circuit after the choice. Write $u$ for the largest circuit size. Define

```math
d_\pi=\min_{S}\left|\pi(S)-1/3\right|,
```

where $S$ ranges over all subsets of the branches.

* If $`d_\pi=0`$, size $`O(s+1)`$ and one positive fair input suffice.
* If $`d_\pi\gt0`$, the one-NOT bit $h$ used in the pair satisfies

```math
M(h)\le O\big(m d_\pi^{-4}(u+1)+m^2 d_\pi^{-8}+s+1\big). \qquad (12)
```

Thus for the families of (6) and each **fixed** law, efficient conversion with polynomial-in-length overhead times linear size is possible precisely when a subset of mass one third exists. The scalar [external list problem](../neg-share-dyadic/price.md) at `beb89e357aac099794c7f572a173fb3024c848a6` needed a partition into three thirds in the absence of an internal tape. Here a single third suffices. For example the law $`(1/3,2/3)`$ works, and no fixed finite external fair tape works, even with unlimited additional positive coins.

## One third suffices

On the subset of mass one third use row zero of the [interior table](obstruction.md#the-pair-and-its-external-law), namely $`B,B,A,A`$. On its complement use a positive fair bit $z$ and the guard

```math
G=[J\ge3]\lor(z\land[J\ge1]).
```

Return $`(\neg G,G)`$ in the interior, with the original positive outside rules. The two values of $z$ give the remaining rows $`A,A,A,B`$ and $`A,B,B,B`$. Each now has unconditional probability one third.

## Why the internal coins cannot divide every branch

Use the same laws $`\mu_j`$ as in the [replacement proof](obstruction.md#replacing-one-block-at-a-time). Increase the absolute constant in the size cap defining $`\delta`$ so it includes **two** frozen positive cuts combined by AND or OR. A cut can come from any branch. Restricting to one block after independently fixing all other inputs and all coins uses $`O(u+1)`$ gates, even if two different branches share the same datum.

For fixed data and a fixed branch let $G$ be the NOT input (zero if absent), $a,c$ the answers, and let probabilities concern the remaining fair coins. Put

```math
\begin{aligned}
x&=\Pr[\neg G,\neg a], &y&=\Pr[\neg G,\neg c],\\[0pt]
f&=\Pr[G,a], &z&=\Pr[G,c],\\[0pt]
A'&=\Pr[a], &B'&=\Pr[c],\\[0pt]
g&=\Pr[G], &e&=\Pr[a=c].
\end{aligned}
```

The events for $x,y$ are downsets in the joint data and coin cube. Their complements and the events for $f,z$ have positive circuits by the first and last odd cuts. We have

```math
1-x+f=g+A',\qquad 1-y+z=g+B',\qquad
|x+y+f+z-1|\le e. \qquad (13)
```

For the last inequality the sum counts one on either mixed answer, and zero or two on the other answers. Write $`E_j`$ for expectation over $`\mu_j`$ and the external branch, with both held fixed inside each product. Put $`U_j=E_j g`$.

### Small errors forced by three transitions

The two positive cuts for the falling coordinate on each step give $`U_{j+1}-U_j\ge1/3-2\delta`$. On top of this increment one can add the excess of the outgoing bit over $`2/3`$ at the earlier point, and the deficit of that same bit below $`1/3`$ at the later point. These statements concern **averages**, since conditional branches need not succeed on their own. All six quantities are nonnegative. Their total is at most $`6\delta`$ since $`U_3-U_0\le1`$. At each interior index the excess on the intended one bit bounds the probability of $11$, and the deficit on the intended zero bit bounds the probability of $00$. Thus

```math
E_1 e+E_2 e\le 6\delta,\qquad
1/3-2\delta\le U_1\le1/3+4\delta,\qquad
2/3-4\delta\le U_2\le2/3+2\delta. \qquad (14)
```

Since $`E_0x\le1/3`$, the first replacement gives $`E_1x\le1/3+\delta`$. Since $`E_3 f\le1/3`$, the last gives $`E_2 f\le1/3+\delta`$. Substitution in (13) using (14), $`E_1 A'\le1/3`$ and $`E_2 A'\ge2/3`$ gives

```math
E_1f\le5\delta,\quad E_2x\le5\delta,\quad E_1x\ge1/3-4\delta. \qquad (15)
```

### Carry a product through the middle replacement

By (13), $`E_1y-E_2y+E_2z-E_1z`$ equals $`U_2-U_1+E_2B'-E_1B'\le4\delta`$. Since $`E_1y-E_2y\ge-\delta`$, we have $`E_2z-E_1z\le5\delta`$. Apply the directed comparison to $`(1-y)z`$ and $`2z-z^2`$. These are acceptance probabilities of a positive AND and a positive OR, respectively, using independent suffixes in the **same branch at the same input**. Hence

```math
E_2z^2-E_1z^2\le11\delta,\qquad
E_1 T\le E_2 T+12\delta,\quad T=(1-y)z-z^2. \qquad (16)
```

At each datum and branch, Harris gives $`xy\le e`$ on two downsets and $`fz\le e`$ on two upsets. Also $`xz\le T+e`$ and $`T\le x+fz+e`$ by (13). It follows from (14)–(16) that

```math
\begin{aligned}
E_1(xz)&\le E_2x+E_2(fz)+E_1e+E_2e+12\delta\le29\delta,\\[0pt]
E_1(x(1-x))&\le E_1(xy)+E_1 f+E_1(xz)+E_1 e\le46\delta. \qquad (17)
\end{aligned}
```

The use of both columns and both directions of association matters. A branch could put all of its rank-zero mass on one color and leave the other color above rank zero. The middle comparison constrains that second possibility.

### Round the branches at a single datum

Let $X$ be the average of $x$ over branches alone. For $`\mu_0`$ data $`X\le1/3`$ pointwise by the success condition. The complement of the event for $`X^2`$ is a positive OR using two **independently selected branches** with fresh suffixes at the same datum. Thus $`E_1X^2\le1/9+\delta`$, so by (15)

```math
E_1[(X-1/3)^2]\le 11\delta/3\le4\delta.
```

For each datum take the subset of branches with $`x\ge1/2`$ and write $R$ for its mass. By convexity of the square and the pointwise rounding error bound $`([x\ge1/2]-x)^2\le x(1-x)`$, (17) gives $`E_1[(R-X)^2]\le46\delta`$. Each subset mass is at least $`d_\pi`$ away from one third, even when the subset depends on the data. Consequently

```math
d_\pi^2\le E_1[(R-1/3)^2]\le2E_1[(R-X)^2]+2E_1[(X-1/3)^2]\le100\delta . \qquad (18)
```

The [same minimax and counting argument](obstruction.md#from-distributional-separation-to-gate-cost) with gap $`d_\pi^2/100`$ now proves (12).

## Counting free coin complements

Give a one-NOT DAG both signs of $l$ fair input bits for free while leaving all other independent fair coins positive. Freezing those $l$ bits gives the setting of (12) with uniform branch weights and $`d_\pi=1/(3\cdot2^l)`$. For $`u\le (n+1)^{O(1)}(S+1)`$ on the [interval examples](obstruction.md#why-this-disproves-the-proposed-size-bound), (12) thus forces

```math
l=\Omega(n^\alpha/\log n). \qquad (19)
```

Indeed the right side of (12) is at most $`2^{8l}(n+1)^{O(1)}(S+1)`$, while the required monotone size grows faster by the interval ratio. The [same premise choices](prices.md#a-power-of-the-supplied-size) apply, in particular $`\alpha=1`$ for the external sparse comparison. This concerns the number of free **complements**, even when the total number of random wires is far larger.

For this family $`n+4`$ such complements suffice at linear cost in $`s+n+1`$. Implement [the finite law (10)](prices.md#the-law-can-itself-use-a-bounded-fair-tape) with both signs of the external word. Compute both signs of the quotient, remainder, activation flag, and target label of the named triple by dual gates, including the copies of $h$ on the **named word**. The costs are linear in $`s+n+1`$. With the row flags choose the appropriate one of the three positive split tests on $J$, invert its result once, and select each color according to the flag and that shared decision. Apply the outside rules. In the correction, use $`\bigwedge_j(\neg x_j\lor y_j)`$ and $`\bigvee_j(\neg x_j\land y_j)`$ on the named word $x$ and actual data $y$. All signs of $x$ are available. Bypass the correction for unassigned triples and set the extra word to a constant pair. Only the selected split test costs a NOT.


### Sharp order for free complements under the sparse premise

The [supervisor's linear tape report, (2)–(3)](../../reports/2026-12-26-070558-linear-tape.md) at `394af06e7b32732bdc504957785569f8553e7453` strengthens the **input to** (12). It is a scalar result about the length of the entire fair tape. We need just its parent and child costs. Under the external sparse premise, for each fixed $`1\le\beta\lt2`$ and large $`m=2^k-1`$ there is a parent on $m$ bits with a one-NOT circuit of size $`O(K)`$ and

```math
M(h)\ge K^\beta\, 2^{\Omega_\beta(m)},\qquad K\ge m^2 .
```

Briefly, the report shares restrictions by the subset of positions fixed to zero. On an interval of width $d$ this gives positive size bounded by a polynomial times the sum of binomial coefficients up to $`d-1`$. At a fixed depth $r$ of bisection the logarithm is at most $`m2^{-r}(r+2)+O(\log m)`$. Choose $r$ so large that multiplying this by $`\beta^r`$ still leaves a linear gap from the assumed root log cost. Follow children maximizing charged size. Expanding along those $r$ steps proves a linear gap between some parent log cost and $`\beta`$ times its larger child's log cost, as required.

Apply the two-output construction with external cap $`S=O(K)`$ and $`n=3m`$. If desired take the largest such $m$ with $`3m\le n`$ and ignore spare data bits, so $`m=\Theta(n)`$ at every large length. If the internal gate bound is at most $`(S+1)^\beta`$ times any fixed polynomial in $n$, then (12) yields

```math
K^\beta\,2^{\Omega_\beta(m)}
\ \le\ 2^{8l}\,\mathrm{poly}(n) K^\beta,
\qquad l=\Omega_\beta(n). \qquad (20)
```

Together with the construction using $`n+4`$ complements, this gives order $n$ on these examples. Even unlimited further positive fair inputs leave this charge in place. The direct negative answer in [the main proof](obstruction.md) requires no sparse assumption.
