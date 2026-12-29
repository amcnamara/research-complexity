# Keeping the full logarithmic factor at intermediate accuracy

Use the [unary model and natural logarithm parameter](upper.md). The elementary [injection bound](sampling.md) loses a factor when $`L=m^{1-o(1)}=o(m)`$. Here we check the stronger lower bound throughout that range. The key is to change the signed test on **blue descriptions only**. The test will still have bounded absolute weight. Its first part uses an ordinary probability distribution with red probability $`(1-p)^n`$. The second part corrects large character means from repeated frequencies.

## A path with two segments

Use the [maps, indices and four arrows](order.md) of the order test, with independent lists for an initial segment and a final segment. For clarity the maps are

```math
 S(c,t,w)=(t_o,\mathbf1,H(t)),\qquad
 P(c,t,w)=(0,R(w),\mathbf0),
```

where $o$ is the initial segment's first $A$ index. In each segment of size $b$ the $t$ positions are $`A_i,C_i`$ and the $w$ positions are the address list and $`D_i`$. In a random order $`a_1=1,a_2,\ldots,a_b`$, independently choose uniform permutations $`\pi,\sigma`$. The arrows indicate the coordinates read, alternately by $R$ and $H$,

```math
 A_{a_i}\longrightarrow \text{a name in live slot }\pi(i)
 \longrightarrow C_{\sigma(i)}
 \longrightarrow D_{a_{i+1}}
 \longrightarrow A_{a_{i+1}}.
```

Use $`a_{b+1}=1`$. The **only change** to the links between positions is that the fixed row $`D_1`$ in each segment copies $`A_1`$ in the *other* segment. Every name in a live slot copies the same $C$ position. Every dead name returns zero. All first arrows can use any name of the corresponding segment for purposes of signed tests. The two lists of varying printed records are disjoint and all intersegment references are fixed.

Fix $a=256$. The final segment has size $n$, the largest power of four with $`(4a+10)n\le m`$. Give it the live and dead lists of [the projection estimate](cycles.md), starting at name $`2an`$ and occupying $`2an`$ names. Each live slot contains $a$ names. Choose the partition guaranteed there. Set

```math
 n^{49/50}\le L\le n/16,\quad
 s=\lfloor\sqrt{nL}/100\rfloor,\quad b_0=\lfloor s/100\rfloor.
 \qquad (1)
```

In particular $`s\ge n^{49/50}`$ for sufficiently large $n$, since $`\sqrt{nL}\ge n^{99/100}`$. Take the initial segment size $q$ to be the largest power of four at most $`b_0`$, so $`q=\Theta(s)`$. It uses a single name per live slot and the same number of dead names, starting at name $2q$. Both reserved address blocks fit and are disjoint. All unreserved coordinates are placed in fixed positions with colour first. There are $`1+5q+(2a+3)n`$ used coordinates, with padding fixed to zero on both maps. The choice of the two blocks makes each variable name range over all its low bits with constant high bits.

As in the order test, zero is always a valid blue source. When all the arrows use their prescribed slots, following the copy equalities visits every $t$ coordinate in a single cycle, so exactly the two constant vectors work as mutual tails with all other tail entries zero. The only other endpoint is red. If any first arrow in the final segment chooses a dead name with all other first arrows using their prescribed slots or dead names, the cycle breaks and only the zero tail works. More generally, if the **first departure in the initial segment** is to a dead name, following the equalities forces $`t_o=0`$ independently of every first arrow in the final segment. Every mutual edge has two blue ends. This last guarantee is what permits a signed correction on unrestricted final names.

## Two measures on the initial segment

Write $B$ for the probability law of the prescribed initial segment and $V$ for its signed order test. Only the varying records of that segment are counted in these measures. The change of the fixed return wire does not change the estimates from [the order proof](order.md). They give

```math
 \|B\|_1=1,\quad \|V\|_1\le10^q,\quad
 |\widehat V(\xi)|\le(4e^2/q^{1/4})^q
 \quad\text{for every character }\xi.
 \qquad (2)
```

Here a hat on a measure is its character integral. The difference $V-B$ is supported entirely on the first-departure cases just described. This is a claim about support **before** multiplying by any signed weights in the final segment. It follows by expanding the first changed factor in equation (4) of the order proof.

## A probability experiment on the final segment

Let $P_p$ denote the law of the entire variable part of the final segment. Each first arrow takes an independent draw from its prescribed slot as in [the projection estimate](cycles.md), including a uniform dead name with probability $p$. The remaining variable records specify the second and third arrows. Conditional on these two lists, the order starting at one remains uniform by the bijection in the order proof. The list of first-arrow names therefore follows exactly the single-cycle experiment of the projection estimate. The final return name $`D_1`$ still denotes the first index for that sampling rule, regardless of the external fixed link.

Fix a character of the final segment. Write $`\lambda_i`$ for its frequency on the low name bits at first-arrow position $A_i$. The character may have arbitrary additional frequencies on every other printed bit. Let $k$ count the nonzero $`\lambda_i`$. Its expectation is a polynomial of degree at most $k$ in $p$, since each of these $k$ independent choices contributes at most one linear factor for fixed order and permutations.

A nonzero frequency is **heavy** if it occurs at least $`t=\lceil n^{9/10}\rceil`$ times, and **light** otherwise. Let $h$ count positions with light frequencies, excluding zero. There are at most $`n^{1/10}`$ distinct heavy frequencies.

**Many light positions.** If $`h\gt b_0`$, the character mean satisfies

```math
 |\widehat P_p|\le n^{-\Omega(s)}
 \qquad (0\le p\le1).
 \qquad (3)
```

To check this, fix the order, then fix both permutations outside the $h$ light positions. The two remaining bijections are independent and uniform. The first-arrow matrix on these rows has entries $`f_{\lambda_i}(j)`$ on the remaining slots. Its operator norm is at most $`3\sqrt{nt}`$. Indeed, keeping one of each distinct row of the raw live sign matrix gives a submatrix of the Walsh matrix of norm $`\sqrt{2an}`$. Repeating each row fewer than $t$ times costs at most $`\sqrt t`$. Averaging disjoint groups of $a$ columns costs a factor $`1/\sqrt a`$, and deleting columns cannot increase norm. The dead contribution is constant across columns with entries at most $`1/\sqrt{an}`$ in magnitude. Its operator norm is at most $`h/\sqrt{an}`$. The assertion follows by taking the mixture.

The second-arrow phases multiply to an arbitrary sign at each slot and $C$ position, since all names in one slot make the same copy. The third-arrow phases give another sign matrix. The two-permutation calculation from [the character bound](order.md#character-bound-by-fixing-the-order), restricted to these $h$ positions, bounds the mean by

```math
 \left(\frac{3e^2\sqrt{nt}}h\right)^h .
```

Here $`\sqrt{nt}=O(n^{19/20})`$ and $`h\ge s/100\ge n^{49/50}/100`$. This proves (3), uniformly in all fixed choices. Every omitted phase or first-arrow expectation has magnitude at most one.

## A low-cost correction for few light positions

For $`j=0,\ldots,b_0`$ put $`w_j=j/(2b_0)`$. Take the Lagrange coefficients $`c_j`$ for evaluating a polynomial of degree at most $`b_0`$ at one from its values at the $`w_j`$. Define

```math
 W(h)=\sum_j c_j w_j^h,\qquad
 W(0)=1,\qquad
 \sum_j|c_j|\le\sum_{j=0}^{b_0}
 \frac{(2b_0)^{b_0}}{j!(b_0-j)!}\le(4e)^{b_0}.
```

This uses $`0^0=1`$. In particular $`W(h)=1`$ for every integer $`h\le b_0`$ with $`h\ge0`$. Multiply each character integral of $P_p$ by

```math
 Q(\lambda)=[k-h\ge s-b_0]\,W(h)
 \qquad (4)
```

and let $`P_p^*`$ be the measure obtained by inversion. This operation is only on first-arrow names, leaving all other values fixed in the original coordinates. It is a real multiplier independent of $p$. We claim

```math
 \|P_p^*\|_1\le e^{-s/2}.
 \qquad (5)
```

We prove this conditional on the second and third arrow lists. For a fixed $w=w_j$, partition the multiplier using the exact set $T$ of heavy frequencies. Require every member of $T$ to be heavy, require the sum of its multiplicities to be at least $`s-b_0`$, and insert the product over every other nonzero frequency of one minus its heavy indicator. Expand that product. If $E$ is the set of extra frequencies in an inclusion-exclusion term, every frequency in $`F=T\cup E`$ must occur at least $t$ times, so terms with $`|F|\gt n^{1/10}`$ vanish.

Prescribe the multiplicities $`d_\lambda`$ for $`\lambda\in F`$ in each surviving term, summing over choices. There are $`\exp(O(n^{1/10}\log n))`$ possible sets, splits and counts in total, since the alphabet has $2an$ elements. The scalar factor for the extra frequencies is $`w^{\sum_{\lambda\in E}d_\lambda}`$, bounded by one. The remaining desired action is precisely the coefficient of $`\prod_{\lambda\in F} z_\lambda^{d_\lambda}`$ in the measure of [the projection estimate](cycles.md), using alphabet $F$ there. Indeed all nonzero letters outside $F$ get the factor $w$ and each occurrence in $F$ contributes its own indeterminate. This observation also covers inclusion-exclusion terms where some extra frequencies are heavy. The powers assigned to them are still those for letters outside the proposed set $T$.

Extract the coefficient on circles of radius two by averaging over independent phases with the opposite exponents. The triangle inequality and the projection estimate bound its norm by

```math
 2^{-\sum_{\lambda\in F}d_\lambda}
 \exp(O(n^{11/20}+n^{1/10}\log n)).
```

The exponent of two is at most $`-(s-b_0)`$. Summing over choices and interpolation weights bounds the log norm by

```math
 -(s-b_0)\ln2+b_0\ln(4e)+O(n^{11/20}+n^{1/10}\log n)\le-s/2
```

for large $n$. The same estimate holds after averaging over the original relay records, since the operation is linear and fixes those records. This proves (5). Interpolating the number of exceptions avoids enumerating their positions. That enumeration could cost much more than $`e^{O(b_0)}`$.

## A single signed test and the error bound

On the two segments with their fixed links, use

```math
 M_p=B\otimes P_p+(V-B)\otimes P_p^* .
```

The first summand is entirely promised and has mean answer $`(1-p)^n`$. The second is entirely blue by the first-departure argument. For this support assertion it matters that all $`2an`$ possible low-bit names are genuine positions. The norm of $M_p$ is at most $`1+(10^q+1)e^{-s/2}\le1+e^{-s/3}`$ for large $n$. There is no amplified error from any mixed input.

For a complete character written as the product of the two segment characters $`\xi,\zeta`$ and a fixed sign, the integral up to that sign is

```math
 \left((1-Q(\lambda))\widehat B(\xi)+Q(\lambda)\widehat V(\xi)\right)
 \widehat P_p(\zeta).
```

This is a polynomial of degree at most $k$ in $p$. If $`k\ge s`$ and $`h\le b_0`$, then $Q=1$ and (2) gives $`n^{-\Omega(s)}`$. If $`h\gt b_0`$, (3) gives the same bound since $`|Q|\le(4e)^{b_0}`$ and the initial-segment factors cost at most $`e^{O(s)}`$. Thus even a joint character on every printed record obeys the required truncation estimate.

Expand an admissible affine sum of mass $C$ in signed characters as in [the sampling proof](sampling.md#testing-the-truncation). Discard the terms with $`k\ge s`$ from its integral against $M_p$, keeping the free constant. The resulting polynomial of degree less than $s$ approximates $`(1-p)^n`$ throughout $[0,1]$ with error at most

```math
 (1+e^{-s/3})\eta + C n^{-\Omega(s)}.
```

The same exterior Chebyshev test on $`[4L/n,1]`$ excludes error at most $`1.1e^{-L}`$. In (1), $`\eta=e^{-L}`$ and eventually $`e^{-s/3}\le1/20`$, so the truncation charge exceeds $`e^{-L}/20`$. Consequently $`\ln C\ge\Omega(s\log n)-L-O(1)=\Omega(s\log n)`$, since $`L=O(s)`$ and $s$ grows. This matches [the upper bound](upper.md) throughout (1). For smaller $L$ use [the injection estimate](sampling.md), since $`n=\Theta(m)`$. For larger $L$ use [the exponential threshold](order.md).

## Checks on this argument

[Join.lean](Join.lean) verifies two consequences for finite sums. In `joined_loss` take $`a=B,b=V,u=P_p,v=P_p^*`$, with $`K=10^q`$ and $`\delta=e^{-s/2}`$. The ordinary part requires pointwise error only where its weight is nonzero. The correction requires magnitude at most $`\eta`$ only where its weight is nonzero. The bound is $`(1+(K+1)\delta)\eta`$ relative to the ordinary mean truth. In `multiplier` the additional hypothesis is the relation between the two final-segment integrals for a given factor. This gives the displayed joint integral. The supplied bounds, support and multiplier relation remain hand proofs.

[cycle_check.py](cycle_check.py) gives separate finite checks. It eliminates the relay positions, naming a live slot by its destination. On two segments of three rows each it checks every binary tail assignment in every reduced case used by the support argument. All 5,376 corrected cases are blue, including 16 cases with 16 tails. The script also evaluates the alternating indicator for all permutations through seven letters, counts completions and free target sets, checks the symmetric tensor moment on all subsets of five integer vectors, and tests the balanced repeated-frequency example. For ten positions on five letters, it compares (4) with the expanded inclusion-exclusion rule on all multiplicity patterns at three interpolation degrees and two repetition thresholds. This exercises terms with extra heavy letters. These tests check identities only. The norm estimates use large $n$.
