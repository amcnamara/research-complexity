# Joint rounding on the two selected families

**Finding for mass.** Even when mixed outputs can depend jointly on all raw bits, tolerance $`1/(8Q)`$ forces **superpolynomial signed mass** on each of the two selected locality-three families. More generally, take any fixed $`0\le\epsilon_0\lt1/4`$. Allow error at most $`\epsilon_0/Q`$ from the nearest grid point on every mixed row. Then

```math
 M\ \ge\ 2^{\Omega_{\epsilon_0}(k^2/\log k)}. \qquad (1)
```

This is a candidate lower bound. We derive it below from the pinned graph construction and an energy estimate, both identified where used. The argument produces local symmetry of the rounding on a face through **each** row in a range of weights. These symmetries may differ from row to row. We transfer only a short list of possible values from this range to the blue row.

## Exact question and scale

Take $`q=2^k`$, $`Q=q^2/2`$ and $`n=2q-1`$. The [graph construction](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/graphs.md) realizes a subcube of source-valid descriptions of two maps with at most three inputs per output. In each of $n$ independent blocks of $`r\ge1`$ pairs of raw bits, a pass means the two members differ in every pair. With $s$ the number passing, rows with $`s=0`$ are blue and rows with $`s=q`$ red. All other rows are mixed due to the extra component. Each raw bit occupies one printed bit. Other printed bits are fixed, so printed conjunctions restrict to raw conjunctions, constants or zero and each raw conjunction lifts at the same cost.

Choose one exact real sum on this whole subcube,

```math
 F=c+\sum_C a_C\mathbf 1_C,\qquad M=\sum_C |a_C|.
```

The offset $c$ is free. Each $C$ is an arbitrary conjunction of printed literals, possibly across blocks. Width, sign and coefficient precision are unrestricted. There are no helpers or random coins. Require $`F=0`$ on blue, $`F=1`$ on red and $`F\in[0,1]`$ on all mixed rows within the stated error of $`\{0,1/Q,\ldots,1\}`$. The rounding itself has no representation cost. The proof uses random choices only to find deterministic restrictions of a given sum.

The graph vertex length $`m_0`$ and total printed length $N$ are

```math
 m_0=2\cdot 4^r+2(22q-4k-13)+2,\qquad
 N=2m_0(3\lceil\log_2 m_0\rceil+8).
```

* Along $`q=4^r`$, we have $`k=2r`$ and $`N=\Theta(qr)`$.
* With $r$ fixed and positive, including $`r=3`$, we have $`N=\Theta(qk)`$.

In both regimes $`\log_2 N=\Theta(k)`$, so (1) gives a lower bound of the form $`N^{\Omega_{\epsilon_0}(\log N/\log\log N)}`$. The mass estimate in $k$ is uniform over $r$. The interpretation in printed length uses the growth regime.

## Signed cancellation and free mixed answers

The broad correspondence between endpoint signs and fixed point indices is prior work. In [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19), a normalized Sink-of-Line instance gives a planar map. Its fixed points correspond to sinks and noncanonical sources of the specified graph, with indices $`+1`$ and $`-1`$ respectively. [Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) checks the two signs. This correspondence does not prescribe a separator's values on mixed descriptions or the price of representing a count in printed literals.

In the [selected graph](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/graphs.md#every-mutual-edge) exclude the distinguished blue source. The main sink is red just at $`s=q`$. The detached component is a loop on the promises and a blue-to-red edge otherwise. The resulting endpoint counts are as follows.

| Pass count | Red sinks | Red sources | Blue sinks | Other blue sources |
|---|---|---|---|---|
| $`s=0`$ | 0 | 0 | 1 | 0 |
| $`s=q`$ | 1 | 0 | 0 | 0 |
| All other counts | 1 | 0 | 1 | 1 |

On mixed rows the two blue endpoints cancel in the signed count. Here the red sink count, signed red count and red endpoint parity all give the same Boolean completion $`D=[s\gt0]`$. The absence of red sources is specific to this family.

Consider the functional $`\Lambda(f)=\sum_x(-1)^{|x|}f(x)`$ on all $`2rn`$ independent raw bits. It kills the offset and has magnitude at most one on every conjunction, since any unmentioned bit gives cancellation. Thus $`|\Lambda(F)|\le M`$. A single block contributes $`\sigma=(-1)^r2^r`$ on its passing words, all of weight $r$, and $`-\sigma`$ on failing words. For a count function $`f(s)`$ this gives

```math
 \Lambda(f)=\sigma^n\sum_{s=0}^n (-1)^{n-s}\binom{n}{s} f(s).
```

It follows that $`|\Lambda(D)|=2^{rn}`$, by subtracting the all-failing layer from the constant one. Choosing $`[s=q]`$ instead gives magnitude $`\binom{n}{q} 2^{rn}`$. Yet changing just the mixed layer $`s=q-1`$ in this latter completion gives $`[s\in\{q-1,q\}]`$, whose value under $`\Lambda`$ is **zero** since $`n=2q-1`$. All three choices obey both promises and the exact grid. The large price of the signed count alone therefore cannot certify a lower bound by this functional for all completions. Bound (1) includes even the cancelling choice, as well as real perturbations and joint choices depending on the entire input.

## What rounding can do

The [previous lower bound](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md) covered a fixed fraction below $`1/64`$ of a grid step for joint answers, and below $`1/6`$ if every rounded value depended only on $s$. The latter already covers $`1/8`$ under that added hypothesis. Averaging over arbitrary raw words can destroy the hypothesis of near integrality. For example use the scaled complement $`Q(1-F)`$ on mixed rows, taking values $`1/8`$ or $`7/8`$ according to the first raw bit. Complementing both members of its pair preserves every pass and interchanges the answers. The mean even at a fixed mixed pass pattern is $`1/2`$. Both promises can be met exactly on the other rows.

There is also a [fourth-power test](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/energy.md#a-limit-to-using-rounding-alone). Keep one permanent pass, $`a\gt4`$ variable blocks and the rest failing, with $`1+a\lt q`$ and $`1+a^4/16\le Q`$. In each variable block choose a passing word and change one raw bit to fail. The entire face is mixed. If $t$ of those blocks pass, set the scaled complement there to

```math
 1+t^4/16-1/32,\qquad
 \text{rounding to}\quad 1+(t^4-(t\bmod2))/16 .
```

The distance is exactly $`1/32`$ by the residues of fourth powers modulo 16. The rounded table has full degree $a$ because parity has top multilinear coefficient $`(-2)^{a-1}`$ and the fourth power has degree at most four. Extend off the face by $Q$ on blue and zero elsewhere. This is globally feasible with arbitrary mass, for example by full row indicators. The local degree-four formula alone gives no cheap extension. The proof below will exclude **every** polynomial mass extension, including ones with different mixed answers off that face. It never bounds the degree of the full rounding.

## Getting uniform real approximants

If (1) fails, pass to a sequence with $`k\to\infty`$ and $`\log_2 M=o(k^2/\log k)`$. The two promises imply $`M\ge1`$. Fix $`\epsilon_0\lt e\lt1/4`$ throughout, taking $`e\lt1/6`$ when $`\epsilon_0=1/8`$. Put

```math
 d=\left\lceil1000\left(4+\frac{\log_2 M}{k}\right)\right\rceil,\qquad
 m=2^{\lfloor 0.99 k\rfloor},\qquad \rho=q^{-10}.
```

Thus $`d=o(k/\log k)`$. Write $K$ for a bound of the form $`\exp(O_{\epsilon_0,e}(d\log(d+2)))=q^{o(1)}`$. It may increase at each use. Fixed powers and any fixed number of products are allowed.

Use the [real restriction argument](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md#uniform-approximation-on-chosen-sets-of-variables) before rounding. Independently in each block choose a uniform passing word for the pass bit one, and flip a uniform single raw bit to get the word for zero. A surviving term of width $l$ in the pass variables gets weight $`(3/2)^l`$. Its expected weight, with zero weight for a killed term, is at most one. Indeed for a block test meeting $`j\ge1`$ pairs, constant one has probability at most $`2^{-j}(1-1/(2r))`$ since the passing word must satisfy the test and flipping a specified literal destroys it. Change has probability at most $`j/(r2^j)`$ since the flipped bit must belong to a touched pair, all other tests must pass, and conditional on this pair being chosen the test on it changes with probability at most one half. The first bound plus $`3/2`$ times the second is at most one for $`j=1`$ and at most $`1/4+3/(4r)`$ for $`j\ge2`$. Independence gives the product estimate.

Fix once and for all a realization of weighted absolute mass at most $M$ by expectation. On this pass cube let $`H=Q(1-F)`$ and $G$ be its pointwise nearest integer. Both are in $`[0,Q]`$. We have $`|H-G|\le\epsilon_0`$, $`H(0)=G(0)=Q`$, and $`H=G=0`$ on the weight $q$ layer.

At any row with at least $q$ zero positions choose a uniform $m$ of them. A term of width $l$ intersects more than $d$ chosen positions with probability at most

```math
 \binom{l}{d+1}q^{-0.01(d+1)}\le (3/2)^l(2q^{-0.01})^{d+1}.
```

This uses sampling without replacement and the binomial expansion. The expected scaled mass of these terms is at most $`QM(2q^{-0.01})^{d+1}\le\rho`$ for large $k$, since $`2q^{-0.01}\le q^{-0.005}`$ eventually. Choose a good set, keep the other positions at the given row and drop these terms. This gives a real polynomial $P$ on $m$ bits through that row, now the zero vertex. Use its multilinear form. On **all** vertices of this restriction, writing $g$ for the restriction of $G$,

```math
 \deg P\le d,\qquad |P-H|\le\rho,\qquad
 -\rho\le P\le Q+\rho,\qquad |P-g|\le e. \qquad (2)
```

The choice of positions and $P$ can depend on the row. The rounded table $G$ is fixed throughout.

## Interpolation at a missing vertex

A degree at most $d$ polynomial on a Boolean face averages to a polynomial of degree at most $d$ in the number of flipped coordinates. In flip variables on $R$ bits a monomial of size $j$ averages to $`\binom{v}{j}/\binom{R}{j}`$ at weight $v$. The weight-zero average is the base value.

Suppose $`R\ge q^\alpha`$ for a fixed $`\alpha\gt0`$ and a univariate polynomial $f$ of degree at most $d$ satisfies $`|f(v)|\le Z`$ for integer $`1\le v\le R`$. At the missing vertex,

```math
 |f(0)|\le (1+K/R)Z. \qquad (3)
```

Indeed use the $`d+1`$ integer nodes $`1+\lfloor i(R-1)/d\rfloor`$ for $`0\le i\le d`$. Their pairwise distances are at least $`R/(2d)`$ for large $k$. On the entire real interval $`[0,R]`$, a Lagrange numerator factor is at most $R$ in magnitude and a product differentiated $j$ times has at most $`d^j`$ terms. Thus $`\sup |f^{(j)}|\le KZ/R^j`$ for $`j=1,2,3`$. This proves (3) by comparison with $`f(1)`$. The derivative bounds also hold when the value at zero is included in the data, and after translating the interval. All applications of (3) use a fixed positive lower exponent for $R$, so $`K/R=o(1)`$.

## A symmetric restriction through each row near red

Let $`w=q-s`$. Fix **any** pass row with $`w=h`$ and $`m/3\le h\le2m/3`$. There are $`q+h-1\ge q`$ zeros. Use (2). On this $m$-bit face let $t$ be the new weight, so $`w=h-t`$ and the entire layer $`t=h`$ is red.

**Control near red.** The [red-layer calculation](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md#near-a-red-layer) only needs the range and the red values. For every $`R\ge1`$,

```math
 |P|\le K(Q/m^2)R^2\qquad\text{if } |t-h|\le R. \qquad (4)
```

For a given vertex off red, average $P$ after turning on $v$ of its zeros uniformly if $`t\lt h`$, or turning off $v$ of its ones if $`t\gt h`$. This polynomial in $v$ is available over at least $`m/3`$ steps, and its bound at integers is $`Q+\rho`$. At $`v=|t-h|`$ its absolute value is at most $`\rho`$. The two neighbors exist. Both outgoing changes are at least $`-2\rho`$, and their sum has magnitude at most $`KQ/m^2`$ by integrating the second derivative bound twice. Thus each change has magnitude at most $`2\rho+KQ/m^2`$. Telescoping back to $`v=0`$ with the same second difference estimate proves (4). On red we have the stronger bound $`\rho`$.

**Exceptional coordinates.** Put $`W=\lfloor q^{0.08}\rfloor`$. For each slice $`|t-h|\le W`$, take a maximal disjoint matching of transpositions $`\tau`$ for which $`g-g\circ\tau`$ is nonzero somewhere on that slice. Use the following input from [the energy proof](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/energy.md#a-slice-through-a-witness), with the [product estimate](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/energy.md#product-energy-and-degree).

> On $`m/4\le t\le 3m/4`$ with $m$ sufficiently large compared to $`d^2`$, a polynomial of degree at most $d$ uniformly within a fixed $`\eta\lt1/2`$ of an integer function nonzero somewhere on that slice has mean square at least $`\exp(-O_\eta(d\log(d+2)))`$ under the uniform slice law.

Here $`P-P\circ\tau`$ meets these hypotheses with $`\eta=2e\lt1/2`$. No fifth differences are used. For each slice the sum over matched swaps of the mean squares of these differences is at most $`4d\,\mathbb E_t P^2`$. To see this, start at a uniform row on the slice. Independently swap or leave each matched pair with equal probabilities. For a fixed starting row the resulting $P$ has degree at most $d$ in the swap signs because the pairs are disjoint. Each sign monomial changes on at most $d$ flips, so orthogonality bounds the sum of squared changes in expectation by $`4d`$ times the second moment. Average over the starting row. The resulting row is uniform, and each flip applies precisely the given transposition.

Each matching therefore has size at most $`4dK\mathbb E_t P^2`$. By (4) the union $E$ of the endpoints over all $`2W+1`$ slices satisfies

```math
 |E|\le K(q/m)^4 W^5=q^{0.44+o(1)}=o(m).
```

Maximality implies that every transposition outside $E$ fixes $g$ in the band. This is the [matching argument](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md#a-common-set-of-exceptional-coordinates) up to the point where the previous proof needed a degree bound on the rounding.

**Extending the swaps.** Suppose such a transposition changes $g$ somewhere. Pick a disagreement closest to weight $h$, at distance $`R\gt W`$. Choose $R$ positions whose flips all move toward weight $h$. Every nonempty subset of these flips gives a smaller distance and hence agreement. On this face the real polynomial $`P-P\circ\tau`$ has magnitude at most $`2e`$ away from the base by (2). Apply (3) to its weight averages. At the base its magnitude is at most $`2e+o(1)`$. Restoring both rounding errors gives

```math
 |g-g\circ\tau|\le 4e+o(1)\lt1
```

at that very disagreement. Integrality is a contradiction. This extends each swap to the entire face without controlling the degree of $g$.

**Cost of the remaining average.** Fix $E$ to zero, preserving the initial row. On the remaining $`m'=m-o(m)`$ bits, transpositions generate every permutation and $g$ has a common integer value $`z(w)`$ at each weight $`t=h-w`$. The mean $`p(w)`$ of $P$ on that layer then has error at most $e$ from $`z(w)`$ by (2), with no amplification. It has degree at most $d$ on $`[h-m',h]`$, an interval containing both signs to distance $`\Omega(m)`$. We have $`z(0)=0`$ and $`\sup|p'''|\le KQ/m^3=o(1)`$ by interpolation.

## The list of possible rounded values

Choose an integer $`J\ge1`$ with $`4e+1/(J+1)\lt1`$ and $`T=\mathrm{lcm}(1,\ldots,J)`$. In the requested case take $`J=T=2`$. Apply [the local integer pattern lemma](pattern.md) with $J$ in place of its parameter $H$. Its integer coefficients satisfy $`AT=z(T)+z(-T)`$ and $`B=z(T)-z(-T)`$. By (4) with $`R=T`$ and (2), both coefficients have absolute value at most a common integer $`L=\lceil K(q/m)^2\rceil=q^{0.02+o(1)}`$ after increasing $K$.

At the initial row $x$ we have $`z(h)=G(x)`$. Since the row was arbitrary, for every $x$ with $`m/3\le w\le 2m/3`$ there exist **integers** $`A,B,C`$ such that

```math
 \begin{aligned}
 2T G(x)&=A w^2+B w+C,\\[0pt]
 |A|,|B|&\le L,\qquad |C|\lt T,\qquad (A,B)\ne(T,0).
 \end{aligned}
 \qquad (5)
```

Call such a triple a label. Only the bounds and the exclusion are uniform. Neither a common choice of free bits nor a common label across rows has been assumed.

Once $`A,B`$ and $`w\bmod 2T`$ are given, $C$ is unique if it exists. Indeed it lies in the open interval $`(-T,T)`$ and is congruent to $`-Aw^2-Bw`$ modulo $`2T`$. The same congruence makes $`(Au^2+Bu+C)/(2T)`$ integral for every $`u\equiv w\bmod 2T`$.

## Keeping a specified vertex while reducing variation

Let $D$ be a real multilinear polynomial of degree at most $d$ bounded by $Z$ in absolute value on a cube of $`b\ge q^\alpha`$ bits for fixed $`\alpha\gt0`$. There is a choice of $`\ell=\lfloor b^{1/4}\rfloor`$ coordinates, with all others fixed to zero, on which

```math
 \sup_y |D(y)-D(0)|\le K Z b^{-1/4}. \qquad (6)
```

Here and below the supremum is on the specified Boolean face. To prove this write $`D(x)=\sum_S c_S\prod_{i\in S}x_i`$. Its multilinear extension to $`[0,1]^b`$ is bounded by $Z$ by averaging under independent bits with the specified means. For any Boolean $y$ interpolate $`D(ty)`$ at $`t=i/d`$ for $`0\le i\le d`$. In each Lagrange basis term the product denominator has magnitude at least $`d^{-d}`$ and the sum of the absolute numerator coefficients is at most $`2^d`$. The coefficient of $`t^j`$, which is the homogeneous part of degree $j$ at $y$, therefore has magnitude at most $`KZ`$ on the Boolean cube.

Put $`y_i=(1+\sigma_i)/2`$ with independent fair signs. In that homogeneous part, the coefficient of a sign product of size $j$ is exactly $`2^{-j}c_S`$ for its own support $S$. Orthogonality gives

```math
 \sum_{|S|=j} c_S^2 \le 4^j K^2 Z^2.
```

For a uniform choice of $`\ell`$ positions the expected sum of the absolute surviving nonconstant coefficients is at most

```math
 \sum_{j=1}^d (\ell/b)^j \sqrt{\binom{b}{j}}\,2^j K Z
 \le K Z\sum_{j=1}^d(2 b^{-1/4})^j
 \le K' Z b^{-1/4}.
```

We used Cauchy–Schwarz and the probability of including a given support. The final $`K'`$ is of the allowed form. Choose a face with at most this sum. Every value differs from the base by at most the sum, proving (6). The prescribed base and the uniform control of every other vertex are both important here.

## Transferring the list to blue

We prove (5) for **every** row with $`m/3\le w\le q`$ and $`w\equiv q\bmod 2T`$ by induction in that progression. The initial interval already satisfies (5). At $`w\gt2m/3`$, fix any row $x$ there. Use (2) on $m$ of its at least $q$ zeros. Form $`b=\lfloor m/(2T)\rfloor`$ groups of $`2T`$ of these bits, leaving the excess bits at zero. Tie the bits of each group to one Boolean variable. The restricted $P$ still has degree at most $d$ after multilinearization. We retain $`P,g`$ for the resulting functions. A row with $t$ groups on has distance parameter

```math
 u=w-2Tt.
```

**First restriction.** Apply (6) to $P$ with $`Z=Q+\rho`$. Leave $`\ell_1=\lfloor b^{1/4}\rfloor=q^{0.2475+o(1)}`$ groups free. Every nonzero vertex there has $`m/3\le u\lt w`$ since $`2T\ell_1=o(m)`$. It has the right residue and therefore a label by induction. On the whole face the variation from $`P(0)`$ is at most

```math
 V_1=K(Q+\rho)b^{-1/4}=o(m^2),
```

since $`2-0.2475\lt1.98`$. For each nonzero vertex and **any** of its labels,

```math
 |2T P(0)-A w^2|
 \le 2T(V_1+e)+4TLw\ell_1+Lw+T=o(w^2).
```

Here $`|w^2-u^2|\le4Tw\ell_1`$ and $`w\gt2m/3`$. The integer $A$ must be the same for all these labels because different multiples of $`w^2`$ are separated by at least $`w^2`$.

**Second restriction.** On this first face subtract the common quadratic term, setting

```math
 D=2T P-Au^2 .
```

The polynomial still has degree at most $d$. On nonzero vertices $`|D|\le Lw+T+2Te`$ by the remaining terms of (5). At the base $`|D|=O(Lw)`$ as well by applying (3) to its weight averages with $`R=\ell_1`$. Now (6) applied to $D$ on these $`\ell_1`$ bits leaves $`\ell_2=\lfloor\ell_1^{1/4}\rfloor=q^{0.061875+o(1)}`$ groups free, and variation from $`D(0)`$ at most

```math
 V_2=K L w\ell_1^{-1/4}=o(w),
```

since $`0.02\lt0.061875`$. At every nonzero vertex on this last face,

```math
 |D(0)-B w|\le V_2+2Te+2TL\ell_2+T=o(w).
```

Consequently $B$ is common too. The residue observation after (5) now gives a single $C$. All three coefficients come from a label at a nonzero vertex and keep its bounds and exclusion.

**Base of the face.** Set $`f(u)=(Au^2+Bu+C)/(2T)`$. At every nonzero vertex of the last face $`f(u)=g`$, so $`|P-f(u)|\le e`$ by (2). This difference has degree at most $d$. Apply (3) once more to its weight averages with $`R=\ell_2`$. We get $`|P(0)-f(w)|\le e+o(1)`$. Since $`f(w)`$ is integral by the chosen group size and $`|P(0)-G(x)|\le e`$, the two integers $`G(x)`$ and $`f(w)`$ differ by at most $`2e+o(1)\lt1`$. Thus they are equal. This proves (5) at $x$. Each induction step uses the original bounds in (2) and (5), so errors do not accumulate along the progression.

**Blue contradiction.** At $`w=q`$ the blue value is $`G(0)=Q`$, hence (5) would give

```math
 T q^2=A q^2+Bq+C.
```

Thus $q$ divides $C$, which forces $`C=0`$ since $`|C|\lt T\lt q`$. Then $q$ divides $B$, which forces $`B=0`$ since $`|B|\le L\lt q`$. Now $`A=T`$, precisely the excluded pair. This contradicts the assumed sequence and proves (1).

## Boundary of the conclusion

The [cheap perturbation](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md#a-perturbation-on-the-cheap-side) on these families uses $`Q(1-F)=w^2/2+w(w-q)/(8q^2)`$, at mass $`O(4^r)`$ and maximum grid distance $`1/2-(q-1)/(8q^2)`$ in steps. At $`w=0,q`$ it has the required values. Thus there is still a gap between the new lower range and a polynomial construction. At $`1/4`$ the swap error budget reaches one and the local approximation argument in [the integer pattern lemma](pattern.md) loses its strict gap. Resolving that fixed tolerance would test both losses.

Any representation on a larger domain meeting the stated conditions here inherits the lower bound by restriction. The forced-endpoint promise by itself puts no grid requirement on mixed outputs. For instance the exact interval answer $`F=1-w^2/q^2`$ has mass $`O(4^r)`$ by expansion in the pass indicators, each a sum of $`2^r`$ disjoint conjunctions. Its scaled complement is a half-integer on odd $w$. Even exact Boolean answers on these families are easy with ordinary shared gates for the block tests and the count. A transfer to arbitrary efficient separators would need to produce a sum meeting the mixed-row grid condition with polynomial mass. The proof provides no such conversion and gives no computational lower bound on those separators.

## Replay and status

Run from the repository root with Lean 4.19.0 and the built sibling Mathlib tree.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-rounding/check.sh
```

* [Pattern.lean](Pattern.lean) checks the bounded-window argument and the integer identities specified [with the local lemma](pattern.md#tests-and-sources).
* [Labels.lean](Labels.lean) checks agreement from a strict error budget, uniqueness of a coefficient at a given scale, transport of integrality, uniqueness of $C$ along the progression and the blue contradiction. [Thin.lean](Thin.lean) proves the finite choice of one face from per-degree cardinality and squared coefficient bounds and individual survival frequencies. The ten printed declarations across the three files use only `propext`, `Classical.choice` and `Quot.sound`.
* [pattern.py](pattern.py) checks the local examples. [joint.py](joint.py) checks raw alternating sums at four sizes. It tests the averaging obstruction on all 64 raw rows at $`q=2,r=1`$, fourth powers on 5 through 13 moving bits with both promises assigned off the face, and interpolation through degree ten. It checks homogeneous energy on a 16-bit example and enumerates all two-coordinate restrictions through zero. On two separate cubes of ten tied groups it tests the arithmetic of successive restrictions when the first two coefficients depend on different bits, including a nonzero remainder. It checks the blue equation over bounded ranges for five periods. These are finite tests.
* The graph embedding and the energy estimate are inputs with their own coverage records. The restriction probabilities, interpolation and norm estimates, use of the energy input, construction of the band, the two successive choices of free coordinates, asymptotic bounds and overall induction are hand proofs. The argument uses no withdrawn analytic degree assertion. There is no end-to-end formalization. Independent review remains open.

## Comparisons and provenance

This continues the same researcher's work on the selected embedding and the grid-slack question. Prior exposure and a prediction were recorded before comparison. The improvements over [the earlier argument](https://github.com/amcnamara/research-complexity/blob/8cdbbe99133ebc7d736d61f34342f3916386b4b8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/slack.md) are the missing-vertex estimate for the swaps, a local periodic list, and the two restrictions transferring it to blue. The implications above use neither the global low-degree claim for very accurate rounding nor a symmetry assumption on the original values.

* [Liu, v1, 6 August 2026, Lemma 3.1 and Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=7) give related restriction and monomial estimates for signed subcubes. Here the rounding is unconstrained in mass and may vary among raw words with the same pass pattern.
* [Filmus, Hatami, Keller and Lifshitz, v3, 28 March 2015, Proposition 3.1 and Theorem 3.3](https://arxiv.org/pdf/1404.3396v3#page=5) ([journal identifier](https://doi.org/10.1007/s11856-016-1355-0)) bound the sum of absolute one-bit influences for bounded low-degree functions, including a pointwise sensitivity bound. For (6) the free coordinates can change together. The proof above controls surviving coefficients of all positive degrees.
* [Bhattacharya, ITCS 2025, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.17/LIPIcs.ITCS.2025.17.pdf#page=2) ([preprint](https://arxiv.org/abs/2402.13952)) gives approximation by a junta in mean square with high probability under random restrictions. Here we need a face through a specified vertex with uniform control, even at the rarest weights. We derive (6) directly.

The comparisons are for attribution. Searches covered scoped program records, local historical and paper search, restriction and rounding terminology, academic titles and sampled citations and references using preprint and published identifiers where found. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) included S2AG computer science of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv updates through 25 December 2026. The historical index reported staleness. Reference lists and recent citations were incomplete. Journal numbering for the influence result was not reconciled with the preprint and no later edition of the Liu statement was used. Priority remains open.
