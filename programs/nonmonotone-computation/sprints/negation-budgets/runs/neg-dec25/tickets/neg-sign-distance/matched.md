# Equal disagreement prices with different costs under full redesign

Use the [full-cube model and price](price.md). For a guard $G$ let $`u(G),v(G)`$ count minimal ones and maximal zeros, respectively. Write $M$ for minimum exact positive size and $R$ for minimum positive size cap over input-independent distributions with at least $`2/3`$ success separately at each input. The sources are exact. The target may use any positive binary DAG, with unlimited sharing and depth.

**Claim under the sparse premise below.** Fix any real $`a\ge1`$. At infinitely many lengths $N$ there are two guards on $N$ essential bits with the same $u$, the same $v$, and the same optimized $P_N$. For one there is a total increasing output essential in all $N$ inputs with one-NOT size $`O(N^a)`$ and

```math
R(F)\ge N^{2a-o(1)}.
\qquad (1)
```

For the other, **every** size $`O(N^a)`$ one-NOT source with increasing output has an exact positive DAG of size $`N^{a+o(1)}`$ or less. For $`a\gt1`$ the source bound in (1) can be taken to be $`N^a`$.

At the same lengths we can prescribe the common price to be $`1+q`$ for **any** integer $q$ in the range

```math
2^{m+6}\le q\le 2^{N/100},\qquad m=N^{o(1)}.
\qquad (2)
```

Here $m$ is the hard core length defined below. For the stated $`N^{a+o(1)}`$ control take $`\log q=N^{o(1)}`$. The general control cost is $`O((s+1)(m+1)(1+\log q))`$ for source size $s$. This includes polynomial elimination for a guard with exponential price. A separate [pair comparison](#same-linear-price-at-the-paired-guard) obtains a fixed power gap at an exactly linear price. The exponents should not be interchanged.

## The mixed control

For $`C=S\land T`$, use lists of the minimal ones $`\mathcal U`$ of $S$ and the maximal zeros $`\mathcal V`$ of $T$. For $`F=A\lor(B\land\neg C)`$ we have

```math
F(x)=A(x)\lor\bigvee_{v\in\mathcal V}B(x\cap v)
\lor\left(B(x)\land\bigwedge_{u\in\mathcal U}A(x\cup u)\right).
\qquad (3)
```

A true word failing $A$ passes $B$. When $T$ is zero some deletion is the identity. Otherwise every insertion makes $C$ true, so total monotonicity forces all the indicated $A$ answers. Conversely a successful deletion gives a true subset. If the last term succeeds and $S$ is true, some insertion is the identity, so $A$ is true. If $S$ is false then $B$ suffices. [Transfer.lean](Transfer.lean) checks the identity without any disjointness hypothesis.

The size is at most $`(2+|\mathcal U|+|\mathcal V|)s-1`$ since each frozen copy costs at most $`s-1`$ and a binary tree combines the answers. This counts the branching of the actual circuit only once within each copy.

## Same linear price at the paired guard

For $`N=2m`$, $`m\ge2`$, put

```math
C_{\rm pair}=\bigvee_{i=1}^m (x_{2i-1}\land x_{2i}),\qquad
C_{\rm easy}=\bigwedge_{i=1}^{m-1}x_i\ \land\space
                 \bigvee_{i=m}^{2m}x_i .
```

The counts are $`(m,2^m)`$ and $`(m+1,m)`$, respectively. Both have $`P_N=m+1`$ by [the unit-height penalty](price.md#what-the-price-buys). Both guards use all inputs essentially and cost $`N-1`$ binary gates. The pair guard admits exact positive size at most $`(m+1)s-1`$ by forcing its pairs. The easy guard uses just one insertion and one deletion in (3), giving at most $`4s-1`$ for every output. For example the OR of all inputs is an essential linear-size output with either guard, using positive branches $`G\land F,G\lor F`$.

The [paired result](../neg-sign-pairs/saving.md) at `77c773cf3b3473c8a9b6161e58d933cd1cc54521`, [independently checked](../neg-check-pairs/review.md) at `9d546129ebf3c11539b34d0194ca490a6ce52d2f`, supplies a linear-size source with $`C_{\rm pair}`$ and $`R(F)\gt N^{1+\delta}`$ for fixed $`\delta\gt0`$ at infinitely many even lengths. This uses the sparse premise. Its $N$ includes the old raw and paired bits, selectors, fresh padding and new partners. Precisely the pinned padding takes $`N=2(J+n_0+S_0+2)`$ for $J$ original pairs, $`n_0`$ raw bits and $`S_0`$ fresh bits from the chosen size cap. All are essential. Thus at the same polynomial price the worst elimination factor can be bounded or grow as a power. This statement uses a lower bound on the final target DAG, with no restriction to branch queries or formulas.

## The hard weight split and its own price

**Only hardness premise.** For all sufficiently large $m$ assume a total increasing bit of ordinary size $`m^{O(1)}`$ with positive size at least $`2^{cm}`$ for some fixed $`c\gt0`$. The [pinned Cslib Frontier theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) gives a selected bipartite host of maximum degree three on each shore of size $`\lfloor m/3\rfloor`$. Use three edge slots per left vertex and ignore any surplus. A positive circuit for all slot words yields the all-pairs subgraph promise circuit by wiring the host edges into their slots. Extra input and constant costs are absorbed into the exponent. Ordinary matching has polynomial size with the host hardwired. This is the external input of the [fixed-price review](../neg-check-price/review.md) at `05f3ab61e48a1b7f2d13c730c6dfb838bf67d134`. See [verification](checks.md).

We reproduce the parameters of the review's binary comparison from [SHARE's bisection](../neg-share-eliminate/price.md#comparing-the-logarithms-of-the-actual-costs) at `b324db8a895f2e73ae287de5ba46b7959a931809`. Let $`m=2^\ell-1`$. Recursively bisect the weight range, clipping the seed to zero below an interval and one above it. At one weight the missing literal for any position is a positive threshold of the other bits. Computing both signs of every ordinary gate and clipping gives uniform polynomial positive size at singleton weights.

Let $`L_i`$ be the maximum of $`\ell^2`$ and the log base two of positive sizes (floored at one) of the clipped functions on aligned intervals of length $`2^i`$. Then $`L_0=\ell^2`$ eventually, $`L_\ell\ge cm`$, and

```math
\max_{0\le i\lt\ell} L_{i+1}/L_i
\ \ge\ (cm/\ell^2)^{1/\ell}=2-o(1).
```

For a maximizing step put $`K=2^{L_i}`$. A parent $h$ has $`M(h)\ge K^{2-o(1)}`$, its children have positive size at most $K$ each, and $`m\le2^{\sqrt{\log_2 K}}=K^{o(1)}`$. Taking $A$ to be the upper child, $B$ the lower and $G$ the threshold at the first weight of the upper child, $`h=A\lor(B\land\neg G)`$. The exact size is at most $`2K+O(m^2)`$, including the NOT and a positive counting table. A majority of $`O(m)`$ independent positive draws can be fixed simultaneously correct on the original $`2^m`$ inputs by the bounded-error tail bound and a union bound. Computing that majority by a positive prefix table costs $`O(m^2)`$. Hence $`R(h)\ge K^{2-o(1)}`$. We never choose a different parent for each draw.

If the cut is at $k$, put $`u=\binom m k`$ and $`v=\binom m{k-1}`$. For the actual cut the [exact covering formula](price.md#thresholds-on-the-entire-cube) applies, with

```math
K^{1-o(1)}\le P_m(G)\le 1+\min(u,v)\le 1+2^m .
\qquad (4)
```

The first inequality follows from the unrestricted positive lower bound and the linear-in-price simulation. This argument does not select a central cut. Even an upper bound $`2^{K^{o(1)}}`$ need not be polynomial in $K$.

There is a different price for the [previous padding to majority](../neg-share-eliminate/price.md#moving-the-not-to-majority-and-calibrating-the-size). For even $`N\ge4m`$ set $`d=N/2-k`$. Clipping on the padding block to $`|z|=d`$ makes a threshold on **all** $N$ bits agree with the old cut there. Restriction gives the same lower bound, while the new guard has $`P_N=(50/27)^N`$ up to polynomial factors by (4) of [the price calculation](price.md#entropy-rate-and-the-optimal-height). At $`N=4m`$ the source cap can be taken to be $`3K`$, with $`N=K^{o(1)}`$. At $`N=\Theta(K^{1/a})`$ with $`a\gt1`$, the padding thresholds cost $`O(N\log^2 N)=o(N^a)`$ by binary comparator sorting. In both settings the original $m$ governs the amplification. Padding positions are essential by moving across the clipped layer on a fixed true input. The old $h$ need not be essential in every original coordinate. The construction next removes that issue and avoids sorting the padding.

## Matching the two boundary counts

The following construction is independent of how much of the power gap the split supplies. It works for any nonconstant increasing one-NOT core on $m$ bits with a guard $G$ essential in all of them. Let $`u=u(G)`$, $`v=v(G)`$. We will use it at the split above. All new blocks are disjoint.

**Boundary arithmetic.** At AND of nonconstant increasing guards on disjoint bits the pair of counts combines as $`(u_1u_2,v_1+v_2)`$. A minimal one requires both minimal ones. A maximal zero fails one factor maximally and has every other bit one. At OR the rule is $`(u_1+u_2,v_1v_2)`$ by duality. Every essential bit stays essential by fixing the other factor to the neutral value.

For any positive integer $b$ of binary length $l$ there is a guard $`S_b`$ of counts $`(l,b)`$ on at most $`3l`$ essential variables, with linear size. Start with one bit for the leading one. For each subsequent digit, OR with a fresh two-bit product to double the second count and increment the first. For digit one additionally AND a fresh bit to increment only the second count. The dual $`T_b`$ has counts $`(b,l)`$. This synthesis includes powers of two and $`b=1`$.

**Matching cores.** Take $j,k'$ the binary lengths of $u,v$, respectively. Both are at most $m$ since neither count can be $`2^m`$. Form the two guards

```math
C_h=G\land\left(\bigvee_{i=1}^{k'} a_i\right)
             \land\left(\bigwedge_{i=1}^{j-1} b_i\right),
\qquad C_e=S_v\land T_u .
```

Omit the last conjunction when $`j=1`$. Both counts are $`(k'u,v+j)`$. The core lengths are at most $`3m`$ and $`6m`$. If they differ by $p$, AND each core with $p$ additional guards, using three inputs per guard on the longer side and four on the shorter. Both choices have counts $`(3,3)`$:

* On three bits use majority.
* On four bits use the OR of the three adjacent pair products on a path. The maximal zero sets are $`\{1,3\},\{1,4\},\{2,4\}`$.

All these positions are essential. The common length is at most $`24m`$ and the new counts are

```math
u_0=3^p k'u,\qquad v_0=v+j+3p\le2^m+19m .
```

The hard guard still factors as $G$ AND an auxiliary guard. The easy guard factors as $`S_v`$ AND a guard with $`j+3p`$ maximal zeros. These identities already give matching prices after appending a common long OR by [the section formula](price.md#two-ways-to-pad-a-guard).

**Prescribing the price.** For a chosen $q$ in (2) put $`d=\lceil\log_2 q\rceil`$ and $`b=q-1-v_0-d`$. The lower bound on $q$ gives $`b\ge1`$ since $`q-\lceil\log_2 q\rceil`$ is nondecreasing and $`v_0\le2^m+19m`$. Let $l$ be the binary length of $b$, at most $d$. Conjoin on both sides the two guards

```math
S_b,\qquad T'=\bigwedge_{i=1}^d(y_i\lor y'_i).
```

Their counts are $`(l,b)`$ and $`(2^d,d)`$. The total counts now agree at $`(u_0 l\,2^d,q-1)`$. The common length $D$ is at most $`24m+5d`$.

Append by AND the disjunction of the remaining $`L=N-D`$ variables. For $`m=N^{o(1)}`$ and (2), $`L\ge2D+4`$ for all sufficiently large $N$. The counts are now exactly

```math
\left(Lu_0 l\,2^d,\ q\right).
```

The first count is at least $q$. By (6) of [the section calculation](price.md#two-ways-to-pad-a-guard) the optimized price on **both** sides is $`q+1`$. The free section there genuinely exists even though every padding bit is essential.

In (3) on the easy side use $`S=S_v\land S_b`$. Its number of minimal ones is $`k'l`$. The remaining factor $T$ has exactly $`j+3p+d+1`$ maximal zeros. Thus the complete positive DAG has size at most

```math
(3+k'l+j+3p+d)s-1=O((s+1)(m+1)(d+1)).
```

Only the positive construction is required at the control. The guard itself has a linear DAG, and the OR of all inputs again supplies an essential output. This is also an unconditional family of guards on which polynomial price is unnecessary for universal polynomial elimination. For example use a one-bit core, take $`q=2^{\lfloor N/100\rfloor}`$ and use the easy side. Every input is essential in the guard, the price is exponential, and the overhead factor in (3) is only linear.

## Preserving the expensive output on the entire cube

Write the final hard guard as $`C=G(x)\land J(z)`$, where $z$ now denotes every new bit and $e$ is the first bit of the last OR block. Let $A,B$ be the old positive branches for $h$. Use the exact one-NOT source

```math
F(x,z)=
\left(J(z)\land\left(A(x)\lor (B(x)\land\neg C)\right)\right)
\lor\left(e\land\bigvee_{i=1}^m x_i\right).
\qquad (5)
```

With $`J=1`$ the inner guard is exactly $G$. With $`J=0`$ the first term is killed. Thus (5) equals $`(J\land h)\lor(e\land\bigvee_i x_i)`$ on **every** input. It is increasing. [Transfer.lean](Transfer.lean) verifies this identity, monotonicity and the restriction $`J=1,e=0`$, available by setting every new bit other than $e$ to one.

Every original bit matters at $`e=1`$, since nonconstant increasing $h$ is zero at the all-zero input. Every new bit except $e$ has its influence in $J$ at $`e=0`$ by the disjoint factors and the other inputs of the last OR. Fix $x$ with $`h(x)=1`$ to expose it. The bit $e$ also matters with all other bits of the last OR zero, all earlier auxiliary bits one and $`h(x)=1`$. The guard uses all variables essentially by disjointness. Thus both length and support are charged.

The source uses at most $`2K+O(m^2+N)`$ gates. This pays for $G$ by a positive prefix table, for every added block of $J$ by a linear circuit, for a single shared evaluation of $J$ and the one NOT, and for the last OR and output gates. Choose $`N=\lceil(8K)^{1/a}\rceil`$. This supplies the claimed source cap, with a constant factor at $`a=1`$. The costs for (3) use the same length and source cap. Every positive draw for (5) restricts with no cost increase and gives its pointwise guarantee on $h$. Thus

```math
R(F)\ge R(h)\ge K^{2-o(1)}=N^{2a-o(1)}.
```

The lengths are unbounded. For example $`q=2^{m+6}`$ gives the stated near-linear overhead relative to input length at $`a=1`$. This matches even the two separate boundary counts. We do not assume that $m$ is logarithmic in $N$, so (2) alone does not provide a nearly quadratic lower bound at **polynomial** price. The [linear-price pair comparison](#same-linear-price-at-the-paired-guard) establishes a fixed power at that scale.
