# How many fractional bits remove the signed mass lower bound?

**Answer.** On both selected locality-three families of [the earlier construction](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/graphs.md), the first grid permitting polynomial mass is exactly **$`2k`$ fractional bits**, for $`q=2^k`$ tending to infinity. Already $`2k-1`$ bits force superpolynomial mass. One bit still costs exponential mass in the number of independent printed bits. Mixed answers may depend on the entire input.

## Model and parameters

Take $`k,r\ge1`$, $`n=2q-1`$ blocks, each of $r$ disjoint pairs of bits. Every raw bit is independent. Passing means that the two bits in **every** pair of the block differ. Write $s$ for the number of passing blocks. On this subcube, blue means $`s=0`$, red means $`s=q`$, and all other rows are mixed. Both promised sides occur. The previous construction realizes exactly this promise with a valid source, including a detached component creating the mixed rows.

In detail, [the encoding and count](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/graphs.md#what-the-description-costs) use $`K=3`$ and

```math
 m=2\cdot 4^r+2(22q-4k-13)+2,\qquad
 N=2m(3\lceil\log_2 m\rceil+8).
```

Each raw bit occurs once in a printed address. All other bits are fixed. A printed conjunction restricts to a constant, zero or a conjunction on the raw bits, and every raw conjunction lifts with the same unit price. This is the only graph input to the proof.

Let $`Q=2^b`$ with $`b\ge0`$ integral. Minimize $`M=\sum_C |u_C|`$ over one exact representation

```math
 F=c+\sum_C u_C\mathbf1_C,\qquad
 F=0\ (s=0),\quad F=1\ (s=q),\quad QF\in\{0,1,\ldots,Q\}\ \text{everywhere}.
```

Denote the minimum by $`M_b`$. The offset is free, the coefficients are arbitrary real numbers, and the columns are conjunctions of printed literals of arbitrary width across arbitrary blocks. Coin flips, auxiliary gates and extra observations are absent. The random choices below are for testing the representation after it is fixed. The grid concerns outputs alone. Width, storage and coefficient precision are uncharged.

## Bounds

Put $`A=2^r-1+2^{-r}`$, $`J=r+1/2`$ and $`D=\lfloor k^2/16384\rfloor`$. Then

```math
\begin{aligned}
 1\le M_b&\le 2^{2rn},\\[0pt]
 M_b&\ge A^{q/Q}/Q && (0\le b\le k),\\[0pt]
 M_b&\ge A^{q/Q}/(2e) && (b\ge0),\\[0pt]
 M_b&\ge J^{D+1}/Q && (b\lt 2k,\ \text{sufficiently large }k),\\[0pt]
 M_b&\le 4\cdot2^r+4\cdot4^r && (b\ge2k).
\end{aligned}
\qquad (1)
```

The first line follows by contrasting two promised rows and by using point indicators. The direct bound with divisor $Q$ holds even if mixed outputs can be arbitrary multiples of $`1/Q`$ outside the unit interval. The fourth line uses the range constraint in an essential way.

For the last line use $`F=1-(1-s/q)^2`$ from [the interval comparison](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/gap.md#the-family). This lies in the interval on $`0\le s\le2q-1`$. Its denominator divides $`q^2`$ and already at $`s=1`$ the numerator $`2q-1`$ is odd. The quadratic therefore uses exactly $`2k`$ fractional bits. Each block indicator is the sum of $`2^r`$ disjoint conjunctions. Expand $`2s/q-s^2/q^2`$ and use that a product of two conjunctions is zero or another conjunction. The mass is at most $`2n2^r/q+(n2^r/q)^2`$.

## A common cost calculation

Independently for each block choose a random pair of linear evaluations on its table, one at a new bit $`y_i=0`$ and one at $`y_i=1`$. Each evaluation sends constants to themselves. Take the tensor product across blocks and extend multilinearly in $y$. The evaluations can be signed. For a fixed column the resulting polynomial factors as

```math
 \prod_{i=1}^{n}(\alpha_i+\beta_i y_i).
```

Suppose that for any single block conjunction and some $`L\ge1`$ the local coefficients satisfy

```math
 \mathbb E\max\{|\alpha_i|,L|\beta_i|\}\le1. \qquad (2)
```

If for **each** outcome the projection of $`QF`$ has a nonzero integer coefficient on some set $S$ of size at least $`d\ge1`$, then

```math
 M\ge L^d/Q. \qquad (3)
```

Indeed select such a set for the projected function, allowing dependence on the completion and all the choices. For the coefficient of the same monomial in any column, its absolute value times $`L^d`$ is bounded by the product of the maxima in (2), pointwise. Independence across blocks puts the expectation of that product at most one. The offset has zero coefficient there. Applying the triangle inequality to the chosen coefficient of $`QF`$ and taking expectations gives $`L^d\le Q M`$. No enumeration of possible sets is charged.

## Actual passes and failures

Independently choose a uniformly random passing word in each block. For $`y_i=1`$ evaluate at that word. For $`y_i=0`$ flip one uniformly random bit of that word and evaluate there. These evaluations preserve the grid and give a genuine pass cube. The projected gap $`Q(1-F)`$ is zero on weight $q$, is $Q$ at zero and takes values in $`\{0,\ldots,Q\}`$. By [the degree proof](degree.md) it has degree above $D$ when $`b\lt 2k`$ and $k$ is large enough. All multilinear coefficients are integers by inclusion-exclusion. The high coefficients of the gap and $`QF`$ differ only in sign.

For (2) use $`L=J`$. A projected block indicator is zero, constant one or a literal. The last two cases cost one and $J$ respectively. An empty conjunction costs one. Suppose $`j\ge1`$ pairs are touched.

* To change the answer, the flipped bit must belong to one of these $j$ pairs. Conditional on its pair, the remaining $`j-1`$ touched pairs must agree with the conjunction, with probability at most $`2^{1-j}`$. Within the chosen pair the chance of change is at most $`1/2`$. A single literal needs the correct member flipped. For two literals, the prescribed pair is either passing or failing, and the appropriate endpoint is uniform among the two words of that kind. Thus the literal probability is at most $`j/(r2^j)\le1/(2r)`$.
* Constant one requires the passing word to satisfy the conjunction, with probability at most $`2^{-j}`$. At $`j=1`$ the flip must also miss the specified bits, giving at most $`(1-1/(2r))/2`$.

For $`j=1`$ the total cost is at most $`(1-1/(2r))/2+J/(2r)=1`$. For $`j\ge2`$ it is at most $`1/4+J/(2r)\le1`$. Applying (3) gives the fourth line of (1).

## Signed evaluations for coarse grids

For each pair independently pin a uniform member to a uniform value. Within one block let $v$ be the unique passing assignment among the $`2^r`$ remaining assignments. Let $`\delta_v`$ be evaluation at $v$, and let $E$ be the alternating sum on the free bits, oriented to give $v$ sign $`+1`$. Thus $E$ kills constants. Use the two linear evaluations

```math
 y_i=1:\ \delta_v,\qquad y_i=0:\ \delta_v-E.
```

The second has total weight one supported entirely on failures, with **integer** weights. In particular the projected $`QF`$ has integer values, zero at weight zero and $Q$ at weight $q$. It may have either sign and can exceed $Q$ elsewhere. This is why we used actual failures in the preceding section.

### Incidence after scaling

Let $`b\le k`$. Write $`a_S`$ for the multilinear coefficients of the projected $`QF`$. These are integers, and $`a_{\varnothing}=0`$. Sum over all inputs of weight $q$ to obtain

```math
 Q\binom{2q-1}{q}=\sum_{|S|\le q} a_S \binom{2q-1-|S|}{q-|S|}. \qquad (4)
```

The binomial on the left is odd. Modulo two, $`(1+z)^{2q}=1+z^{2q}`$, so all coefficients of $`(1+z)^{2q-1}`$ are odd. For $`0\lt i\lt q/Q`$ put $`u=2q-1-i`$ and $`C_i=\binom{u}{q-i}=\binom{u}{q-1}`$. Then

```math
 (q-i)C_i=q\binom{u}{q},\qquad q\mid iC_i.
```

The largest power of two dividing $i$ is strictly smaller than $`2^{k-b}`$, so $`2^{b+1}\mid C_i`$. Consequently (4) needs a nonzero coefficient indexed by a set with $`q/Q\le |S|\le q`$. This step uses integrality only after projecting the values. It places no arithmetic constraint on the real coefficients $`u_C`$.

### Block cost

For a block conjunction $C$, write $`P=\delta_v(C)`$ and $`B=E(C)`$. The constant and slope are $`P-B`$ and $B$. A nonzero $B$ requires every free bit specified and every pin compatible. Then $`|B|=1`$ and $`|P-B|\le1`$, since $`P=1`$ would give $`B=1`$. If any pair is untouched then $`B=0`$, so the cost is at most one.

Otherwise every pair is touched. In a pair with one literal, the specified member must remain free. In a pair with two, the pinned value must agree. Thus $`\Pr(B\ne0)=2^{-r}`$. If $C$ is compatible with passing, $`\Pr(P=1)=2^{-r}`$, and $`\Pr(P=1,B\ne0)\ge4^{-r}`$. Indeed a single literal needs a particular orientation and free member, while two compatible literals need only the orientation. If incompatible, $P$ vanishes. In all cases

```math
 \mathbb E\max\{|P-B|,A|B|\}
 =A\Pr(B\ne0)+\Pr(P=1,B=0)
 \le A2^{-r}+2^{-r}-4^{-r}=1 .
```

Now (3) with $`d=q/Q`$ proves the second line of (1).

### A direct test with one fractional bit

Simply clearing a denominator of two makes the total red contribution even in the earlier parity test. Even the old real face sums can all vanish. Take $`q=4`$ and set the successive scaled values $`2F`$ at weights zero through seven to $`0,0,1,2,2,0,0,0`$. On every old face, four blocks are active and all other blocks fail. Each active block has one passing assignment after pinning. Its alternating sum is one on the pass and minus one on the failure set after orientation. Thus the full alternating sum is $`6-8+2=0`$.

Equation (4) still forces degree at least two. More generally **every** one-bit filling costs at least $`A^{q/2}/2`$, without any condition that rows of equal weight agree. At $`q=64,r=3`$ this is $`(57/8)^{32}/2`$.

## A bound from Boolean completion

For the interval grid there is also a general way to omit the growing divisor $Q$ in the second line of (1) at the cost of a constant. It applies on any domain with two promised sides and conjunction columns. Form the Boolean function

```math
 \binom{QF}{Q}=\frac{Q^Q}{Q!}\prod_{j=0}^{Q-1}(F-j/Q).
```

It equals one precisely at $`F=1`$ and is zero at every other grid value. From one point of each promise we have $`|c|\le M`$ and $`|c-1|\le M`$. Hence $`|c-t|\le M`$ for $`0\le t\le1`$. Each factor has mass at most $`2M`$ even when charging the offset. Expanding products still gives conjunctions or zero. The Boolean minimum therefore satisfies

```math
 M_0\le (2M_b)^Q Q^Q/Q!\le(2eM_b)^Q,
```

using $`\sum_{j=1}^Q\log j\ge\int_1^Q\log t\,dt`$ with natural logarithms. Combine this with $`M_0\ge A^q`$ to get the third line of (1). This argument alone has little force when $`Q\ge q`$.

## Why the range matters

As an adverse test, replace the interval grid by **all** multiples of $`1/Q`$ with the promised values unchanged. In this relaxation the degree requirement $`u=q/Q`$ from (4) is exact when $`b\le k`$. Indeed

```math
 \binom{q}{u}=Q\binom{q-1}{u-1}=Qv
```

with $v$ odd by the same parity calculation. Choose an integer $`0\le a\lt u`$ with $`av\equiv1\pmod u`$ and let $`c'=(1-av)/u`$. The case $`u=1`$ uses $`a=0`$ and $`c'=1`$. Take

```math
 QF=a\binom{s}{u}+c's.
```

At $`s=q`$ the right hand side is $`Q(av+uc')=Q`$, and at $`s=0`$ it vanishes. Its multilinear degree on the pass cube is at most $u$, matching the lower bound. For $`u=2`$ this gives $`\binom{s}{2}-(q/2-1)s`$ for $`QF`$, which is negative at $`s=1`$ for $`q\ge4`$.

The binomial in $s$ is a sum over $u$-subsets of products of pass indicators. For fixed $u$, the mass after expansion is polynomial in $N$, since $`|c'|\le 1+v`$ and the two unscaled terms cost at most $`a\binom{n}{u}2^{ru}`$ and $`|c'|n2^r`$. Thus on $`q=4^r`$ the relaxed problem permits polynomial mass exactly when $`k-b`$ is bounded above. For $`b\ge k`$ use $`s/q`$. For an unbounded deficit, the second line of (1) gives superpolynomial growth along a subsequence. This control shows where the degree argument for bounded outputs adds information beyond divisibility.

## A check on the denominator

The power-of-two assumption on the **denominator** first enters the last exclusion in [the degree proof](degree.md#the-list-and-its-propagation). Keep $`q=2^k`$ and allow any integer $`1\le Q\le q^2`$. On the two stated families, polynomial mass is possible precisely for denominators in the following list, up to finitely many exceptional sizes.

```math
 \frac{q(q-1)}2,\quad \frac{q(q+1)}2,\quad q(q-1),\quad q^2.
```

Indeed the degree argument through propagation still gives $`2Q=a q(q+1)+c q(q-1)`$ with $`a,c`$ nonnegative integers if the degree is at most $D$. For $`q\ge4`$ one has $`a+c\le2`$ and the displayed list exhausts the positive possibilities. If $Q$ is absent, actual failures and (3) still force mass at least $`J^{D+1}/Q`$.

Conversely put $`w=q-s`$ and define $`2Q(1-F)=a w(w+1)+c w(w-1)`$. Both products are even and nonnegative at integer arguments. On $`1-q\le w\le q`$ each is maximized at $q$, with a possible tie. The scaled gap therefore lies between zero and $Q$ and has the correct values at zero passes and at $q$ passes. Expansion gives polynomial mass by the same conjunction count as for the original quadratic. Thus a denominator just below $`q^2`$ can already work, while the preceding **dyadic** denominator cannot.

## Printed length and scope

For $`q=4^r`$ we have $`N=\Theta(qr)`$ and $`k=2r`$. For $`r=3`$ fixed, $`N=\Theta(qk)`$. In either family, (1) yields the following conclusions.

* With one fractional bit, $`\log_2 M_1=\Theta(rq)`$. This is linear in $N$ for the first family and of order $`N/\log N`$ for the second.
* At any $`b\lt 2k`$, the logarithm of the cost is at least $`(D+1)\log_2 J-b=\Omega(k^2\log_2(r+1))`$ for large $k$. Hence a sequence of precisions permitting a polynomial bound in $N$ must eventually satisfy $`b\ge 2k`$. Otherwise every fixed polynomial fails on a subsequence.
* At and above $`2k`$ bits the quadratic costs $`O(q)`$ in the first family and at most $`288`$ in the second.

More generally $`\log_2 N=\Theta(k+r)`$. The same exact threshold follows whenever $`k+r=o(k^2\log_2(r+1))`$. Even for arbitrary growth of $r$, the first scale is $`\Theta(k)`$. To see necessity, on any subsequence with $`b\le k/2`$ the third line of (1) gives $`\log_2 M_b=\Omega(r2^{k/2})`$, using $`\log_2 A=\Omega(r)`$. This exceeds every constant times $`k+r`$. Sufficiency at $`2k`$ follows from $`4^r\le N`$. We have not determined the exact cutoff for every faster growth rate of $r$, or matched the bounds at all intermediate precisions.

These conclusions concern **selected descriptions**. A representation on the full promise that also obeys the grid on these mixed rows inherits the lower bounds by restriction. The quadratic is only required to be correct here. Freely chosen mixed answers on the full domain need not satisfy any grid. A Boolean circuit can count passing blocks with $`O(qr)`$ gates on this family. This comparison concerns absolute coefficient mass in the specified literal basis and gives no lower bound for unrestricted circuits or running time.

## Verification and comparisons

Run [check.sh](check.sh) from the repository root with the same Lean and Mathlib setup as [the degree proof](degree.md#checks-and-scope).

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/check.sh
```

* [blocks.py](blocks.py) enumerates all block conjunctions, orientations and local choices for $`r=1,2,3`$, finding equality in (2) on some nonempty terms for each projection. It checks all 81 fillings on the $`q=2`$ pass cube at one bit, the vanishing four-block example, twelve signed projections of one asymmetric raw table at $`q=4,r=2`$, and incidences, relaxed grid examples and the denominator list through $`k=9`$. Signed mixed values went below zero and above the permitted range for actual evaluations.
* [slices.py](slices.py) replays asymmetric examples at $`q=4,8`$, interpolation identities, dyadic exclusion through $`k=20`$ and the size inequalities at three large exponents. These are finite controls.
* [Incidence.lean](Incidence.lean) proves the odd count, divisibility and the existence of the large index in (4) given the layer equation and zero coefficient at the empty set. Index the sum only by subsets of size at most $q$. [Projection.lean](Projection.lean) proves the adaptive product bound and (3) given (2), the chosen sets and a unit lower bound on the scaled coefficient magnitudes. Use the column weights multiplied by $Q$ there. [Quadratic.lean](Quadratic.lean) checks the end of the degree argument. [Difference.lean](Difference.lean) proves the long-step bound on a finite integer table from a constant nonzero top unit difference. That difference follows by hand from the leading term in the application. The twelve printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.
* The two local probability bounds, interpretation of tensor evaluations, derivation of (4), Boolean conversion and most of the degree argument are hand proofs. The embedding uses the earlier pinned graph proof.

**Prior work.** [Liu, v1, 6 August 2026, Lemma 3.1 and Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=7) bounds a monomial weight under a two-sided restriction tree and transfers witnesses. Here affine block evaluations include signed combinations. The integer unit comes from one coefficient selected after all choices. [Xu, Liu, Wu and Zhang, v1, 28 November 2026, page 3](https://arxiv.org/pdf/2611.38909v1#page=3) define free real degree without restrictions on omitted layers. In our pass cube $`s/q`$ already works with that freedom.

[De Graaf and Valiant, Lemma 3, equation (2.1) and Section 3](https://www.cs.purdue.edu/homes/pvaliant/levelsets.pdf#page=3) ([SIAM publication, 2005](https://doi.org/10.1137/S0895480103433562)) use base-prime digits and layer relations. Their digit method supplies another route to the coarse degree step. Reduce the integer multilinear coefficients of projected $`QF`$ modulo $`2Q`$, expand them into repeated monomials, and take the elementary symmetric polynomial of order $Q$ in that list over the field of two elements. Its value is bit $b$ of the sum, by the coefficient of $`z^Q`$ in the binary factorization of $`(1+z)^{\text{sum}}`$ modulo two. This distinguishes weight zero from $q$ with degree at most $Q$ times the projected degree. Applying the parity case of (4) forces degree at least $q$ for the extracted bit. This comparison gives no near-quadratic denominator requirement on its own. See [the degree comparisons](degree.md#checks-and-scope) for the slice results.

This continues the previous Boolean and interval comparison by the same researcher. Searches included published program records, historical and paper semantic queries, academic title and abstract searches on slice juntas, signed subcubes, symmetric partial functions and modular layers, and references and citations under preprint and journal identifiers where available. The [local academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) included the 10 November 2026 S2AG computer science snapshot with citing years from 2020, July 2026 Crossref links to arXiv and arXiv changes through 25 December 2026. The history index reported staleness. Citation coverage was sparse for recent preprints and some journal identifiers. The new partial-function preprint had no matched S2AG record. The de Graaf and Valiant comparison used the author copy and publication metadata. No external theorem is needed beyond the stated internal embedding and the elementary arguments given here. Priority and independent review remain open.
